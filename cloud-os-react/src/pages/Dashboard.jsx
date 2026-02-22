import { api } from "../api";

export default function Dashboard() {
  const createVM = async () => {
    const res = await api.post("/cloud/vm/docker?name=myvm&cpu=2&ram=2048");
    alert(JSON.stringify(res.data));
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>☁️ Ashiru Global Cloud OS</h1>
      <button onClick={createVM}>Create VM</button>
    </div>
  );
}
