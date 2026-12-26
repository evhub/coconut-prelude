#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1a9d254d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/RebaseRelativePaths.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.RebaseRelativePaths: links relative to the file that they're
in, for a document made of several, whose tokens have the names of their files.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import imageSpec  #12 (line in Coconut source)
from prelude.Commonmark.Inlines import linkSpec  #12 (line in Coconut source)
from prelude.Commonmark.Inlines import pLink  #12 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import ReferenceMap  #13 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #14 (line in Coconut source)
from prelude.Commonmark.Tokens import SourcePos  #15 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #16 (line in Coconut source)
from prelude.Commonmark.Types import image  #16 (line in Coconut source)
from prelude.Commonmark.Types import link  #16 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #17 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #18 (line in Coconut source)
from prelude.Network.URI import parseURI  #18 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #19 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #20 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #20 (line in Coconut source)


_schemes = frozenset("""
    aaa aaas about acap acct acr adiumxtra afp afs aim appdata apt attachment aw barion beshare bitcoin blob
    bolo browserext callto cap chrome chrome-extension cid coap coaps com-eventbrite-attendee content crid cvs
    data dav dict dis dlna-playcontainer dlna-playsingle dns dntp dtn dvb ed2k example facetime fax feed
    feedready file filesystem finger fish ftp geo gg git gizmoproject go gopher graph gtalk h323 ham hcp http
    https hxxp hxxps hydrazone iax icap icon im imap info iotdisco ipn ipp ipps irc irc6 ircs iris iris.beep
    iris.lwz iris.xpc iris.xpcs isostore itms jabber jar jms keyparc lastfm ldap ldaps lvlt magnet mailserver
    mailto maps market message mid mms modem mongodb moz ms-access ms-browser-extension ms-drive-to
    ms-enrollment ms-excel ms-gamebarservices ms-getoffice ms-help ms-infopath ms-media-stream-id ms-officeapp
    ms-project ms-powerpoint ms-publisher ms-search-repair ms-secondary-screen-controller
    ms-secondary-screen-setup ms-settings ms-settings-airplanemode ms-settings-bluetooth ms-settings-camera
    ms-settings-cellular ms-settings-cloudstorage ms-settings-connectabledevices ms-settings-displays-topology
    ms-settings-emailandaccounts ms-settings-language ms-settings-location ms-settings-lock
    ms-settings-nfctransactions ms-settings-notifications ms-settings-power ms-settings-privacy
    ms-settings-proximity ms-settings-screenrotation ms-settings-wifi ms-settings-workplace ms-spd
    ms-sttoverlay ms-transit-to ms-virtualtouchpad ms-visio ms-walk-to ms-whiteboard ms-whiteboard-cmd ms-word
    msnim msrp msrps mtqp mumble mupdate mvn news nfs ni nih nntp notes ocf oid onenote onenote-cmd
    opaquelocktoken pack palm paparazzi pkcs11 platform pop pres prospero proxy pwid psyc qb query redis
    rediss reload res resource rmi rsync rtmfp rtmp rtsp rtsps rtspu secondlife service session sftp sgn shttp
    sieve sip sips skype smb sms smtp snews snmp soap.beep soap.beeps soldat spotify ssh steam stun stuns
    submit svn tag teamspeak tel teliaeid telnet tftp things thismessage tip tn3270 tool turn turns tv udp
    unreal urn ut2004 v-event vemmi ventrilo videotex vnc view-source wais webcal wpid ws wss wtai wyciwyg
    xcon xcon-userid xfire xmlrpc.beep xmlrpc.beeps xmpp xri ymsgr z39.50 z39.50r z39.50s doi isbn javascript
    pmid
""".split())  #47 (line in Coconut source)


# (on Windows too, wherever this is)
_absolute = _re.compile(r"/|[A-Za-z]:[\\/]|\\\\")  #51 (line in Coconut source)


def _is_uri(path: str) -> bool:  #54 (line in Coconut source)
    _coconut_case_match_to_0 = parseURI(escapeURIString(str.isascii, path))  #54 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut_sentinel  #55 (line in Coconut source)
        uri = _coconut_sentinel  #55 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #55 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #55 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_0[0]  #55 (line in Coconut source)
            _coconut_case_match_check_0 = True  #55 (line in Coconut source)
    if _coconut_case_match_check_0:  #55 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #55 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
        return uri.uriScheme.replace(":", "").lower() in _schemes  #55 (line in Coconut source)
    return False  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_uri)  #54 (line in Coconut source)


def rebasePath(pos: SourcePos, path: str) -> str:  #59 (line in Coconut source)
    """
    rebasePath :: SourcePos -> Text -> Text
    -- a path that's relative to the source at pos (Haskell's module doesn't
    --  export this)
    """  #64 (line in Coconut source)
    folder = takeDirectory(pos.sourceName)  #65 (line in Coconut source)
    elsewhere = path[:1] in ("", "#") or _absolute.match(path) or _is_uri(path)  #66 (line in Coconut source)
    return path if elsewhere or folder in ("", ".") else folder + "/" + path  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rebasePath)  #59 (line in Coconut source)


@do  #70 (line in Coconut source)
async def _suffix(  #71 (line in Coconut source)
    make: _coconut.typing.Callable[[str, str, T.Any], T.Any],  #72 (line in Coconut source)
    refs: ReferenceMap,  #73 (line in Coconut source)
    name: str  #74 (line in Coconut source)
    ) -> Parsec[_coconut.typing.Callable[[T.Any], T.Any]]:  #75 (line in Coconut source)
    pos = await getPosition  #76 (line in Coconut source)
    info = await pLink(refs, name)  #77 (line in Coconut source)
    target = rebasePath(fromMaybe(pos, info.linkPos), info.linkDestination)  #78 (line in Coconut source)
    return pure(lambda x: addAttributes(info.linkAttributes, make(target, info.linkTitle, x)))  #79 (line in Coconut source)


#: rebaseRelativePathsSpec :: (Monad m, IsInline il, IsBlock il bl) => SyntaxSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_suffix)  #70 (line in Coconut source)


rebaseRelativePathsSpec = SyntaxSpec(syntaxBracketedSpecs=[  #83 (line in Coconut source)
    imageSpec._replace(bracketedSuffix=_coconut_partial(_suffix, image)),  #84 (line in Coconut source)
    linkSpec._replace(bracketedSuffix=_coconut_partial(_suffix, link))])  #85 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "rebasePath",  #90 (line in Coconut source)
    "rebaseRelativePathsSpec"]  #91 (line in Coconut source)
