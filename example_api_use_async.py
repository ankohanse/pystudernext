
# Notes:
# 1 Before running the example, install the 'pystudernext' library locally:
#   - Open a command prompt at the root of this project
#   - run: pip install -e .    (or python -m pip install -e .)
#
# 2. Set the correct values for GATEWAY_HOST and GATEWAY_PORT below
#

import asyncio
import logging
import sys

from pystudernext import AsyncNextApi, NextApi
from pystudernext import NextDeviceFamilies, NextDeviceFamiliesFlag
from pystudernext import NextDataset, NextDatapoint
from pystudernext import NextValueItem, NextValueSet
from pystudernext import DEFAULT_PORT
from helper import RunHelper

# Setup logging to StdOut
logging.basicConfig(stream=sys.stdout, level=logging.DEBUG)
logger = logging.getLogger(__name__)


# Set these values before running this example
# Host/ip address and port number of the Next Gateway
GATEWAY_HOST = "192.168.88.254"
GATEWAY_PORT = 502

async def main():
    dataset = await NextDataset.async_get_instance(flags={ NextDeviceFamiliesFlag.ADD_TEST: True })

    param_2103 = dataset.get_by_address(2103, NextDeviceFamilies.SYSTEM)
    param_0318 = dataset.get_by_address( 318, NextDeviceFamilies.BATTERY)
    param_5100 = dataset.get_by_address(5100, NextDeviceFamilies.NEXT3)
    param_6900 = dataset.get_by_address(6900, NextDeviceFamilies.NEXT3)
    param_6902 = dataset.get_by_address(6902, NextDeviceFamilies.NEXT3)
    param_1815 = dataset.get_by_address(1815, NextDeviceFamilies.AC_SOURCE)

    # For testing
    param_840 = dataset.get_by_address(840, NextDeviceFamilies.TEST1)
    param_841 = dataset.get_by_address(841, NextDeviceFamilies.TEST1)
    param_842 = dataset.get_by_address(842, NextDeviceFamilies.TEST1)
    param_843 = dataset.get_by_address(843, NextDeviceFamilies.TEST1)
    param_844 = dataset.get_by_address(844, NextDeviceFamilies.TEST1)
    param_868 = dataset.get_by_address(868, NextDeviceFamilies.TEST1)
    param_870 = dataset.get_by_address(870, NextDeviceFamilies.TEST1)

    api = AsyncNextApi(GATEWAY_HOST, GATEWAY_PORT, flags={NextDeviceFamiliesFlag.ADD_TEST:True})    
    try:
        if not await api.start():
            logger.info(f"Did not connect to Next Gateway")
            return

        # Retrieve individual params
        logger.info(f"")
        logger.info(f"Retrieve params via individual calls")

        value = await api.request_value(param_2103, "SYS")    # System slave range is 1 to 1, or use "SYS"
        logger.info(f"SYS {param_2103.address}: {value} {param_2103.unit or ''} ({param_2103.name})")

        value = await api.request_value(param_0318, "BAT_1")  # Battery slave range is 2 to 6, or use "BAT_1" to "BAT_5"
        logger.info(f"BAT_1 {param_0318.address}: {value} {param_0318.unit or ''} ({param_0318.name})")

        value = await api.request_value(param_5100, "NX3_1")  # Next3 slave range is 14 to 28, or use "NX3_1" to "NX3_15"
        logger.info(f"NZ3_1 {param_5100.address}: {value} {param_5100.unit or ''} ({param_5100.name})")

        value = await api.request_value(param_6900, "NX3_1")  # Next3 slave range is 14 to 28, or use "NX3_1" to "NX3_15"
        logger.info(f"NZ3_1 {param_6900.address}: {value} {param_6900.unit or ''} ({param_6900.name})")

        value = await api.request_value(param_6902, "NX3_1")  # Next3 slave range is 14 to 28, or use "NX3_1" to "NX3_15"
        logger.info(f"NZ3_1 {param_6902.address}: {value} {param_6902.unit or ''} ({param_6902.name})")

        # logger.info(f"")
        # logger.info(f"Retrieve a set of infos and params in one call")
        #
        # request_data = NextValueSet([
        #     NextValueItem(param_844, "TST"),
        #     NextValueItem(param_840, "TST"),
        #     NextValueItem(param_841, "TST"),
        #     NextValueItem(param_842, "TST"),
        #     NextValueItem(param_843, "TST"),
        # ])
        # response_data = await api.request_values(request_data)    # System slave range is 1 to 1, or use "SYS"
        # logger.info(f"response_data: {len(response_data.items)}")
        # for item in response_data.items:
        #     logger.info(f"{item.code} {item.datapoint.nr}: {item.value} {item.datapoint.unit} ({item.datapoint.name})")

        # Retrieve and Update param 1815 (Grid feedin allowed))
        logger.info(f"")
        logger.info(f"Retrieve and then update a param")

        value = await api.request_value(param_1815, "ACS_1")  # AC Source slave range is 7 to 8, or use "ACS_1" to "ACS_2"
        logger.info(f"ACS_1 {param_1815.address}: {value} {param_1815.unit} ({param_1815.name})")

        value = True
        if await api.update_value(param_1815, value, "ACS_1"):
            logger.info(f"ACS_1 {param_1815.address} updated to {value} {param_1815.unit} ({param_1815.name})")

    except Exception as e:
        logger.info(f"Unexpected exception: {str(e)}")

    finally:
        logger.info(f"")
        await api.stop()



RunHelper.run(main)  # main loop