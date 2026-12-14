// SPDX-License-Identifier: GPL-3.0-or-later
// Language folder of the game's own message archive (Bootup_<lang>.pack / Msg_<lang>.product.ssarc).
//
// The upstream build reads USen. Select another language at configure time, e.g.
//   cmake ... -DBOTW_MSG_LANG=EUfr
// Valid BOTW folders: USen USes USfr EUen EUes EUfr EUde EUit EUnl EUru JPja KRko CNzh TWzh.
// The package manifest resolves its own text through "msbt_lang" ({REGION}{LANG}); keep both on
// the same language, or the manifest text and the text this module reads will disagree.
#pragma once

#include <string>
#include <string_view>

#ifndef BOTW_MSG_LANG
#define BOTW_MSG_LANG "USen"
#endif

namespace botw {

inline constexpr std::string_view msg_lang = BOTW_MSG_LANG;

/// "romfs:/Pack/Bootup_<lang>.pack#Message/Msg_<lang>.product.ssarc#"
inline std::string msg_archive_prefix() {
    std::string out = "romfs:/Pack/Bootup_";
    out += msg_lang;
    out += ".pack#Message/Msg_";
    out += msg_lang;
    out += ".product.ssarc#";
    return out;
}

} // namespace botw
