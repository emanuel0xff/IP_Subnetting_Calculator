import ipaddress
import pandas as pd
import openpyxl as ox

def list_subnets_to_excel(base_network_cidr, new_prefix, filename='subnets.xlsx'):
    try:
        base_network = ipaddress.IPv4Network(base_network_cidr, strict=False)

        if new_prefix <= base_network.prefixlen:
            print(f"New prefix (/ {new_prefix}) must be larger than base network prefix (/ {base_network.prefixlen}).")
            return

        subnets = list(base_network.subnets(new_prefix=new_prefix))
        print(f"Total Subnets: {len(subnets)}\nGenerating Excel file...")

        data = []

        for i, subnet in enumerate(subnets):
            hosts = list(subnet.hosts())
            if hosts:
                first_host = f"{hosts[0]}/{new_prefix}"
                last_host = f"{hosts[-1]}/{new_prefix}"
                host_range = f"{first_host}\n  - \n{last_host}"
                usable_hosts = len(hosts)
            else:
                first_host = last_host = host_range = "N/A"
                usable_hosts = 0

            data.append({
                "Subnet #": i + 1,
                "Network Address": f"{subnet.network_address}/{new_prefix}",
                "Subnet Mask": str(subnet.netmask),
                "Broadcast Address": f"{subnet.broadcast_address}/{new_prefix}",
                "First Host": first_host,
                "Last Host": last_host,
                "Host Range": host_range,
                "Usable Hosts": usable_hosts
            })

        df = pd.DataFrame(data)

        # Save to Excel with line breaks preserved
        try:
            df.to_excel(filename, index=False, engine='openpyxl')
            print(f"Excel file '{filename}' created successfully!")
        except Exception as e:
            print(f"Error writing Excel file: {e}")

    except ValueError as e:
        print(f"Invalid input: {e}")

if __name__ == "__main__":
    base_network = input("Enter base network (e.g., 192.168.10.0/24): ")
    try:
        new_prefix = int(input("Enter new subnet prefix (e.g., 27): "))
    except ValueError:
        print("Prefix must be an integer.")
        exit()
    list_subnets_to_excel(base_network, new_prefix)
