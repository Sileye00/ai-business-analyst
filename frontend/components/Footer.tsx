import { Github, Linkedin, Mail, ExternalLink } from 'lucide-react'

export default function Footer() {
  return (
    <footer className="bg-white border-t border-gray-200 mt-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {/* About */}
          <div>
            <h3 className="text-lg font-bold text-gray-900 mb-3">AI Business Analyst</h3>
            <p className="text-sm text-gray-600 mb-4">
              Multi-agent AI system for business intelligence powered by Microsoft AI Platform
            </p>
            <div className="flex items-center space-x-2">
              <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
              <span className="text-xs text-gray-500">4 AI Agents Active</span>
            </div>
          </div>

          {/* Technologies */}
          <div>
            <h3 className="text-sm font-semibold text-gray-900 mb-3 uppercase tracking-wide">
              Powered By
            </h3>
            <ul className="space-y-2 text-sm text-gray-600">
              <li className="flex items-center">
                <span className="w-2 h-2 bg-blue-500 rounded-full mr-2"></span>
                Microsoft Agent Framework
              </li>
              <li className="flex items-center">
                <span className="w-2 h-2 bg-purple-500 rounded-full mr-2"></span>
                Azure MCP
              </li>
              <li className="flex items-center">
                <span className="w-2 h-2 bg-green-500 rounded-full mr-2"></span>
                Microsoft Foundry
              </li>
              <li className="flex items-center">
                <span className="w-2 h-2 bg-orange-500 rounded-full mr-2"></span>
                GitHub Copilot
              </li>
            </ul>
          </div>

          {/* Hackathon Info */}
          <div>
            <h3 className="text-sm font-semibold text-gray-900 mb-3 uppercase tracking-wide">
              Hackathon
            </h3>
            <p className="text-sm text-gray-600 mb-2">
              Microsoft AI Dev Days Hackathon 2026
            </p>
            <p className="text-xs text-gray-500 mb-4">
              Feb 10 - Mar 15, 2026
            </p>
            <a 
              href="https://github.com/Sileye00/ai-business-analyst" 
              target="_blank" 
              rel="noopener noreferrer"
              className="inline-flex items-center text-sm text-blue-600 hover:text-blue-800 font-medium"
            >
              View on GitHub
              <ExternalLink className="h-3 w-3 ml-1" />
            </a>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="mt-8 pt-6 border-t border-gray-200">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <p className="text-xs text-gray-500">
              © 2026 AI Business Analyst. Built for Microsoft AI Dev Days Hackathon.
            </p>
            <div className="flex items-center space-x-4 mt-4 md:mt-0">
              <span className="text-xs text-gray-500">Made with</span>
              <div className="flex items-center space-x-2">
                <span className="text-xs font-medium text-gray-700">Next.js</span>
                <span className="text-gray-300">•</span>
                <span className="text-xs font-medium text-gray-700">FastAPI</span>
                <span className="text-gray-300">•</span>
                <span className="text-xs font-medium text-gray-700">Azure</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </footer>
  )
}