function Sidebar() {
  return (
    <aside className="w-64 min-h-screen bg-white border-r border-gray-200">

      {/* Logo */}
      <div className="h-20 flex items-center px-6 border-b border-gray-200">
        <h1 className="text-lg font-bold text-gray-900">
          University Portal
        </h1>
      </div>

      {/* Navigation */}
      <nav className="p-4">

        <p className="text-xs font-semibold text-gray-400 uppercase px-3 mb-3">
          Main Menu
        </p>

        <div className="space-y-1">

          <button className="w-full flex items-center gap-3 px-3 py-3 rounded-lg bg-blue-50 text-blue-600 font-medium">
            <span>⌂</span>
            <span>Dashboard</span>
          </button>

          <button className="w-full flex items-center gap-3 px-3 py-3 rounded-lg text-gray-600 hover:bg-gray-50">
            <span>👤</span>
            <span>My Profile</span>
          </button>

          <button className="w-full flex items-center gap-3 px-3 py-3 rounded-lg text-gray-600 hover:bg-gray-50">
            <span>📚</span>
            <span>Academic Records</span>
          </button>

          <button className="w-full flex items-center gap-3 px-3 py-3 rounded-lg text-gray-600 hover:bg-gray-50">
            <span>💰</span>
            <span>Finance</span>
          </button>

          <button className="w-full flex items-center gap-3 px-3 py-3 rounded-lg text-gray-600 hover:bg-gray-50">
            <span>⚠️</span>
            <span>Complaints</span>
          </button>

          <button className="w-full flex items-center gap-3 px-3 py-3 rounded-lg text-gray-600 hover:bg-gray-50">
            <span>🔔</span>
            <span>Notifications</span>
          </button>

        </div>

        <div className="border-t border-gray-200 my-6" />

        <p className="text-xs font-semibold text-gray-400 uppercase px-3 mb-3">
          Account
        </p>

        <button className="w-full flex items-center gap-3 px-3 py-3 rounded-lg text-gray-600 hover:bg-gray-50">
          <span>⚙️</span>
          <span>Settings</span>
        </button>

      </nav>

    </aside>
  );
}

export default Sidebar;