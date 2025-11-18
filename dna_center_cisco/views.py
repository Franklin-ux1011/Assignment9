from django.shortcuts import render
from django.http import HttpResponse
from .dnac_api import DNAC_Manager
from .mongo_logger import log_action

dnac_manager = DNAC_Manager()


def home(request):
    return render(request, "dna_center_cisco/home.html")


def auth_view(request):
    token = dnac_manager.get_auth_token()
    success = token is not None

    log_action(
        action="authenticate",
        success=success,
        details="Token retrieved" if success else "Authentication failed"
    )

    return render(request, "dna_center_cisco/auth.html", {
        "token": token,
        "success": success,
    })


def devices_view(request):
    devices = dnac_manager.get_network_devices()
    success = devices is not None

    log_action(
        action="list_devices",
        success=success,
        details=f"{len(devices)} devices found" if devices else "Failed to fetch devices"
    )

    return render(request, "dna_center_cisco/devices.html", {
        "devices": devices or [],
        "success": success,
    })


def interfaces_view(request):
    device_ip = request.GET.get("ip")  # from query string ?ip=10.10.20.1
    interfaces = []
    success = False

    if device_ip:
        interfaces = dnac_manager.get_device_interfaces(device_ip)
        success = interfaces is not None

        log_action(
            action="show_interfaces",
            device_ip=device_ip,
            success=success,
            details=f"{len(interfaces)} interfaces" if interfaces else "Failed or no interfaces"
        )

    return render(request, "dna_center_cisco/interfaces.html", {
        "device_ip": device_ip,
        "interfaces": interfaces or [],
        "success": success if device_ip else None,  # None when no search yet
    })

