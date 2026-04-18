import tkinter as tk
from tkinter import messagebox

# ---------------- BLOCKCHAIN SIMULATION ----------------
ledger = {}

# ---------------- FUNCTIONS ----------------

# Assignment 1: Create Asset
def create_asset():
    asset_id = entry_id.get()
    owner = entry_owner.get()
    asset = entry_asset.get()

    if asset_id in ledger:
        output.set("❌ Asset already exists")
    else:
        ledger[asset_id] = {"owner": owner, "asset": asset}
        output.set(f"✅ Asset Created:\nID: {asset_id}\nOwner: {owner}\nAsset: {asset}")

# Assignment 2: View Assets
def view_assets():
    if not ledger:
        output.set("⚠ No assets found on blockchain")
        return

    result = "📜 All Assets (Blockchain Ledger):\n\n"
    for aid, details in ledger.items():
        result += f"ID: {aid} | Owner: {details['owner']} | Asset: {details['asset']}\n"

    output.set(result)

# Assignment 3: Transfer Ownership
def transfer_asset():
    asset_id = entry_id.get()
    new_owner = entry_owner.get()

    if asset_id not in ledger:
        output.set("❌ Asset not found")
    else:
        old_owner = ledger[asset_id]["owner"]
        ledger[asset_id]["owner"] = new_owner
        output.set(f"🔄 Ownership Transferred\nFrom: {old_owner} ➝ To: {new_owner}")

# ---------------- GUI ----------------

root = tk.Tk()
root.title("Hyperledger Fabric Portfolio System")
root.geometry("500x400")

tk.Label(root, text="Blockchain Asset Portfolio", font=("Arial", 14, "bold")).pack(pady=10)

# Inputs
tk.Label(root, text="Asset ID").pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Label(root, text="Owner Name").pack()
entry_owner = tk.Entry(root)
entry_owner.pack()

tk.Label(root, text="Asset Name (Certificate/Project)").pack()
entry_asset = tk.Entry(root)
entry_asset.pack()

# Buttons
tk.Button(root, text="Create Asset (A1)", command=create_asset, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="View Assets (A2)", command=view_assets, bg="blue", fg="white").pack(pady=5)
tk.Button(root, text="Transfer Ownership (A3)", command=transfer_asset, bg="orange", fg="white").pack(pady=5)

# Output
output = tk.StringVar()
tk.Label(root, textvariable=output, justify="left", wraplength=450).pack(pady=20)

root.mainloop()