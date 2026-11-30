import Sidebar from "../components/layout/sidebar";

function StudentPortal() {
  return (
    <div className="min-h-screen bg-gray-100 flex">

      <Sidebar />

      <main className="flex-1 p-8">
        <h1 className="text-2xl font-bold text-gray-900">
          Student Portal
        </h1>

        <p className="text-gray-500 mt-2">
          Welcome to your university portal.
        </p>
      </main>

    </div>
  );
}

export default StudentPortal;