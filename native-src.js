import { Capacitor } from '@capacitor/core'
import { LocalNotifications } from '@capacitor/local-notifications'

window.PillNative = {
  isNative: Capacitor.isNativePlatform(),
  LocalNotifications
}
