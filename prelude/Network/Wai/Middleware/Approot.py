#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x30afd2fd

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/Approot.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.Approot (from the wai-extra package): what an
application's urls start with, such as https://example.com, for getApproot to
give wherever it's needed.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import os as _os  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.Data.Vault.Lazy import Key  #11 (line in Coconut source)
from prelude.Data.Vault.Lazy import insert  #11 (line in Coconut source)
from prelude.Data.Vault.Lazy import lookup  #11 (line in Coconut source)
from prelude.Data.Vault.Lazy import newKey  #11 (line in Coconut source)
from prelude.Network.Wai import Middleware  #12 (line in Coconut source)
from prelude.Network.Wai import Request  #12 (line in Coconut source)
from prelude.Network.Wai.Request import guessApproot  #13 (line in Coconut source)


class ApprootMiddlewareNotSetup(Exception):  #16 (line in Coconut source)
    """
    data ApprootMiddlewareNotSetup = ApprootMiddlewareNotSetup
    """  #19 (line in Coconut source)


_KEY: Key[bytes] = unIO(newKey())  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)


def approotMiddleware(get_root: _coconut.typing.Callable[[Request], IO[bytes]]) -> Middleware:  #25 (line in Coconut source)
    """
    approotMiddleware :: (Request -> IO ByteString) -> Middleware
    """  #28 (line in Coconut source)
    return lambda app: lambda req, respond: get_root(req).__bind__(  #29 (line in Coconut source)
        lambda root: app(req._replace(vault=insert(_KEY, root, req.vault)), respond))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approotMiddleware)  #25 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def hardcoded(root: bytes) -> Middleware:  #34 (line in Coconut source)
    """
    hardcoded :: ByteString -> Middleware
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(approotMiddleware)(const(IO.__pure__(root)))  #38 (line in Coconut source)


#: fromRequest :: Middleware
#: -- from the host that each request says that it's for, which can be anything
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hardcoded)  #34 (line in Coconut source)


fromRequest: Middleware = approotMiddleware(_coconut_base_compose(guessApproot, (IO.__pure__, 0, False)))  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def envFallbackNamed(name: str) -> IO[Middleware]:  #46 (line in Coconut source)
    """
    envFallbackNamed :: String -> IO Middleware
    -- from the environment variable, or if it isn't set, from each request
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #51 (line in Coconut source)
        lambda: hardcoded(  #52 (line in Coconut source)
            _os.environ[name].encode()  #53 (line in Coconut source)
        ) if name in _os.environ else fromRequest)  #54 (line in Coconut source)


#: envFallback :: IO Middleware
if not TYPE_CHECKING: _coconut_lazy_annotate_def(envFallbackNamed)  #46 (line in Coconut source)


envFallback: IO[Middleware] = envFallbackNamed("APPROOT")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def getApprootMay(req: Request) -> Maybe[bytes]:  #62 (line in Coconut source)
    """
    getApprootMay :: Request -> Maybe ByteString
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(lookup)(_KEY, req.vault)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getApprootMay)  #62 (line in Coconut source)


def getApproot(req: Request) -> bytes:  #69 (line in Coconut source)
    """
    getApproot :: Request -> ByteString
    """  #72 (line in Coconut source)
    _coconut_case_match_to_0 = getApprootMay(req)  #73 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
        _coconut_match_set_name_root = _coconut_sentinel  #74 (line in Coconut source)
        root = _coconut_sentinel  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #74 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #74 (line in Coconut source)
            _coconut_match_set_name_root = _coconut_match_temp_0[0]  #74 (line in Coconut source)
            _coconut_case_match_check_0 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_0:  #74 (line in Coconut source)
        root = _coconut_match_set_name_root  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
        return root  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #76 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            raise ApprootMiddlewareNotSetup()  #77 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #73 (line in Coconut source)
                _coconut.match_already_handled()  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #73 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getApproot)  #69 (line in Coconut source)


__all__ = [  #80 (line in Coconut source)
    "ApprootMiddlewareNotSetup",  #81 (line in Coconut source)
    "approotMiddleware",  #82 (line in Coconut source)
    "hardcoded",  #83 (line in Coconut source)
    "fromRequest",  #84 (line in Coconut source)
    "envFallbackNamed",  #85 (line in Coconut source)
    "envFallback",  #86 (line in Coconut source)
    "getApprootMay",  #87 (line in Coconut source)
    "getApproot"]  #88 (line in Coconut source)
