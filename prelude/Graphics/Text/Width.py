#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3920929

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Graphics/Text/Width.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Text.Width: how many columns of a terminal text takes.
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



import unicodedata as _unicodedata  #5 (line in Coconut source)

# (what terminals draw as wide, which is a little more than Unicode says is)
_wide = (  #8 (line in Coconut source)
    (0x1100, 0x115F),  #9 (line in Coconut source)
    (0x2329, 0x232A),  #10 (line in Coconut source)
    (0x2E80, 0x303E),  #11 (line in Coconut source)
    (0x3040, 0xA4CF),  #12 (line in Coconut source)
    (0xAC00, 0xD7A3),  #13 (line in Coconut source)
    (0xF900, 0xFAFF),  #14 (line in Coconut source)
    (0xFE10, 0xFE19),  #15 (line in Coconut source)
    (0xFE30, 0xFE6F),  #16 (line in Coconut source)
    (0xFF00, 0xFF60),  #17 (line in Coconut source)
    (0xFFE0, 0xFFE6),  #18 (line in Coconut source)
    (0x20000, 0x2FFFD),  #19 (line in Coconut source)
    (0x30000, 0x3FFFD))  #20 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    @memoize(None)  #24 (line in Coconut source)
    def _width(c: str) -> int:  #24 (line in Coconut source)

        if c == "\0":  #27 (line in Coconut source)
            return 0  #27 (line in Coconut source)
        if ord(c) < 32 or 0x7F <= ord(c) < 0xA0:  #28 (line in Coconut source)
            return -1  #28 (line in Coconut source)
        if c == "\xad":  #29 (line in Coconut source)
            return 1  #29 (line in Coconut source)
        if (_unicodedata.category(c) in ("Mn", "Me", "Cf")  #31 (line in Coconut source)
            or 0x1160 <= ord(c) <= 0x11FF  #32 (line in Coconut source)
            or c == "\u200b"):  #33 (line in Coconut source)
            return 0  #31 (line in Coconut source)
        return 2 if any(  #35 (line in Coconut source)
            (first <= ord(c) <= last for first, last in _wide)  #36 (line in Coconut source)
            ) or _unicodedata.east_asian_width(c) in ("W", "F") else 1  #37 (line in Coconut source)


else:  #24 (line in Coconut source)
    @memoize(None)  #24 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": 'str', "return": 'int'})  #25 (line in Coconut source)
    def _width(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
        if not _coconut_match_check_0:  #27 (line in Coconut source)
            if _coconut_match_args_len == 1:  #27 (line in Coconut source)
                if _coconut_match_args[0] == "\0":  #27 (line in Coconut source)
                    if not _coconut_match_kwargs:  #27 (line in Coconut source)
                        _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)

                return 0  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #28 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                c = _coconut_match_set_name_c  #28 (line in Coconut source)
                if ord(c) < 32 or 0x7F <= ord(c) < 0xA0:  #28 (line in Coconut source)

                    return -1  #28 (line in Coconut source)
                else:  #28 (line in Coconut source)
                    _coconut_match_check_0 = False  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                if _coconut_match_args[0] == "\xad":  #29 (line in Coconut source)
                    if not _coconut_match_kwargs:  #29 (line in Coconut source)
                        _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)

                return 1  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #30 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                c = _coconut_match_set_name_c  #30 (line in Coconut source)
                if (_unicodedata.category(c) in ("Mn", "Me", "Cf")  #31 (line in Coconut source)
                    or 0x1160 <= ord(c) <= 0x11FF  #32 (line in Coconut source)
                    or c == "\u200b"):  #33 (line in Coconut source)

                    return 0  #31 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #35 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_2  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                c = _coconut_match_set_name_c  #35 (line in Coconut source)

                return 2 if any(  #35 (line in Coconut source)
                    (first <= ord(c) <= last for first, last in _wide)  #36 (line in Coconut source)
                    ) or _unicodedata.east_asian_width(c) in ("W", "F") else 1  #37 (line in Coconut source)



        if _coconut_match_check_0 is False:  #25 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _width', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




@_coconut_tco  #40 (line in Coconut source)
def wcwidth(c: str) -> int:  #40 (line in Coconut source)
    """
    wcwidth :: Char -> Int
    -- 0 for a character that combines with the one before, 2 for a wide one
    --  (such as an emoji), and -1 for a control character
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(_width)(c)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wcwidth)  #40 (line in Coconut source)


def wcswidth(s: str) -> int:  #49 (line in Coconut source)
    """wcswidth :: String -> Int"""  #50 (line in Coconut source)
    return len(s) if s.isascii() and s.isprintable() else sum(map(_width, s))  #51 (line in Coconut source)


#: wctwidth, wctlwidth :: Text -> Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(wcswidth)  #49 (line in Coconut source)


wctwidth = wcswidth  #55 (line in Coconut source)
wctlwidth = wcswidth  #56 (line in Coconut source)


def safeWcwidth(c: str) -> int:  #59 (line in Coconut source)
    """safeWcwidth :: Char -> Int -- control characters are 0"""  #60 (line in Coconut source)
    return max(0, _width(c))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeWcwidth)  #59 (line in Coconut source)


def safeWcswidth(s: str) -> int:  #64 (line in Coconut source)
    """safeWcswidth :: String -> Int"""  #65 (line in Coconut source)
    return len(s) if s.isascii() and s.isprintable() else sum(map(safeWcwidth, s))  #66 (line in Coconut source)


#: safeWctwidth, safeWctlwidth :: Text -> Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeWcswidth)  #64 (line in Coconut source)


safeWctwidth = safeWcswidth  #70 (line in Coconut source)
safeWctlwidth = safeWcswidth  #71 (line in Coconut source)


__all__ = [  #74 (line in Coconut source)
    "wcwidth",  #75 (line in Coconut source)
    "wcswidth",  #76 (line in Coconut source)
    "wctwidth",  #77 (line in Coconut source)
    "wctlwidth",  #78 (line in Coconut source)
    "safeWcwidth",  #79 (line in Coconut source)
    "safeWcswidth",  #80 (line in Coconut source)
    "safeWctwidth",  #81 (line in Coconut source)
    "safeWctlwidth"]  #82 (line in Coconut source)
