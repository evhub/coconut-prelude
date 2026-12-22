#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8b676b8

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/String.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.String: Strings (strs) and functions on them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.instances import defines  #7 (line in Coconut source)
from prelude.base.instances import method  #7 (line in Coconut source)
from prelude.base.instances import noInstance  #7 (line in Coconut source)
from prelude.base.newtype import Wrapper  #8 (line in Coconut source)
from prelude.base.types import String  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.List import lines  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.List import words  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.List import unlines  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.List import unwords  # NOQA (re-exported)  #10 (line in Coconut source)


class IsString(T.Protocol):  #13 (line in Coconut source)
    """
    class IsString a where
        fromString :: String -> a
    -- defined with a __fromString__ static method
    """  #18 (line in Coconut source)
    @staticmethod  #19 (line in Coconut source)
    def __fromString__(s: str) -> T.Any:  #20 (line in Coconut source)
        ...  #20 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #20 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def fromString(s: str, tp: T.Any=...) -> T.Any:  #23 (line in Coconut source)
        """
    fromString :: IsString a => String -> a
    -- fromString(s, T) is s as a T, which defaults to str (Haskell uses
    --  this for string literals, whose type it infers); a newtype around a
    --  string type wraps it
    """  #23 (line in Coconut source)

        ...  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    @_coconut_match_params('0 s, tp=...', {"s": 'str', "tp": 'T.Any', "return": 'T.Any'})  #29 (line in Coconut source)
    def fromString(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """
    fromString :: IsString a => String -> a
    -- fromString(s, T) is s as a T, which defaults to str (Haskell uses
    --  this for string literals, whose type it infers); a newtype around a
    --  string type wraps it
    """  #23 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #23 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #23 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #23 (line in Coconut source)
        if TYPE_CHECKING:  #23 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #23 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #23 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #31 (line in Coconut source)
            if TYPE_CHECKING:  #31 (line in Coconut source)
                s = _coconut_sentinel  #31 (line in Coconut source)
                tp = _coconut_sentinel  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #31 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #31 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #31 (line in Coconut source)
                if _coconut_match_temp_1 is _coconut_sentinel:  #31 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut.globals().copy()  #31 (line in Coconut source)
                    _coconut_match_temp_2.update(_coconut.locals())  #31 (line in Coconut source)
                    if not TYPE_CHECKING:  #31 (line in Coconut source)
                        try:  #31 (line in Coconut source)
                            _coconut_match_temp_2["str"] = str  #31 (line in Coconut source)
                        except _coconut.NameError:  #31 (line in Coconut source)
                            pass  #31 (line in Coconut source)

                    if _coconut_match_set_name_s is not _coconut_sentinel:  #31 (line in Coconut source)
                        _coconut_match_temp_2["s"] = _coconut_match_set_name_s  #31 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_1 = str', _coconut_match_temp_2)  #31 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_2["_coconut_match_temp_1"]  #31 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #31 (line in Coconut source)
                    s = _coconut_match_set_name_s  #31 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #31 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #31 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(tp, "__fromString__")):  #31 (line in Coconut source)
                _coconut_match_check_0 = False  #31 (line in Coconut source)

            if _coconut_match_check_0:  #31 (line in Coconut source)

                    if TYPE_CHECKING:  #31 (line in Coconut source)
                        assert (defines)(tp, "__fromString__")  #31 (line in Coconut source)
                    return _coconut_tail_call_of(method(tp, "__fromString__"))(s)  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #32 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                s = _coconut_sentinel  #32 (line in Coconut source)
                tp = _coconut_sentinel  #32 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #32 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #32 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #32 (line in Coconut source)
                if _coconut_match_temp_4 is _coconut_sentinel:  #32 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.globals().copy()  #32 (line in Coconut source)
                    _coconut_match_temp_5.update(_coconut.locals())  #32 (line in Coconut source)
                    if not TYPE_CHECKING:  #32 (line in Coconut source)
                        try:  #32 (line in Coconut source)
                            _coconut_match_temp_5["str"] = str  #32 (line in Coconut source)
                        except _coconut.NameError:  #32 (line in Coconut source)
                            pass  #32 (line in Coconut source)

                    if _coconut_match_set_name_s is not _coconut_sentinel:  #32 (line in Coconut source)
                        _coconut_match_temp_5["s"] = _coconut_match_set_name_s  #32 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_4 = str', _coconut_match_temp_5)  #32 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_5["_coconut_match_temp_4"]  #32 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #32 (line in Coconut source)
                    s = _coconut_match_set_name_s  #32 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #32 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #32 (line in Coconut source)
            if _coconut_match_check_0 and not (tp is str):  #32 (line in Coconut source)
                _coconut_match_check_0 = False  #32 (line in Coconut source)

            if _coconut_match_check_0:  #32 (line in Coconut source)

                    if TYPE_CHECKING:  #32 (line in Coconut source)
                        assert tp is str  #32 (line in Coconut source)
                    return s  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #33 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #33 (line in Coconut source)
            if TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #33 (line in Coconut source)
                s = _coconut_sentinel  #33 (line in Coconut source)
                tp = _coconut_sentinel  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #33 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #33 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_6  #33 (line in Coconut source)
                if _coconut_match_temp_7 is _coconut_sentinel:  #33 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.globals().copy()  #33 (line in Coconut source)
                    _coconut_match_temp_8.update(_coconut.locals())  #33 (line in Coconut source)
                    if not TYPE_CHECKING:  #33 (line in Coconut source)
                        try:  #33 (line in Coconut source)
                            _coconut_match_temp_8["str"] = str  #33 (line in Coconut source)
                        except _coconut.NameError:  #33 (line in Coconut source)
                            pass  #33 (line in Coconut source)

                    if _coconut_match_set_name_s is not _coconut_sentinel:  #33 (line in Coconut source)
                        _coconut_match_temp_8["s"] = _coconut_match_set_name_s  #33 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_7 = str', _coconut_match_temp_8)  #33 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_8["_coconut_match_temp_7"]  #33 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #33 (line in Coconut source)
                    s = _coconut_match_set_name_s  #33 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #33 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #33 (line in Coconut source)
            if _coconut_match_check_0 and not (tp is bytes):  #33 (line in Coconut source)
                _coconut_match_check_0 = False  #33 (line in Coconut source)

            if _coconut_match_check_0:  #33 (line in Coconut source)

                    if TYPE_CHECKING:  #33 (line in Coconut source)
                        assert tp is bytes  #33 (line in Coconut source)
                    return _coconut_tail_call_of(s.encode)("latin-1")  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #34 (line in Coconut source)
                s = _coconut_sentinel  #34 (line in Coconut source)
                tp = _coconut_sentinel  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #34 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #34 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_9  #34 (line in Coconut source)
                if _coconut_match_temp_10 is _coconut_sentinel:  #34 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.globals().copy()  #34 (line in Coconut source)
                    _coconut_match_temp_11.update(_coconut.locals())  #34 (line in Coconut source)
                    if not TYPE_CHECKING:  #34 (line in Coconut source)
                        try:  #34 (line in Coconut source)
                            _coconut_match_temp_11["str"] = str  #34 (line in Coconut source)
                        except _coconut.NameError:  #34 (line in Coconut source)
                            pass  #34 (line in Coconut source)

                    if _coconut_match_set_name_s is not _coconut_sentinel:  #34 (line in Coconut source)
                        _coconut_match_temp_11["s"] = _coconut_match_set_name_s  #34 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_10 = str', _coconut_match_temp_11)  #34 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_11["_coconut_match_temp_10"]  #34 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_set_name_s is not _coconut_sentinel:  #34 (line in Coconut source)
                    s = _coconut_match_set_name_s  #34 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #34 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #34 (line in Coconut source)
            if _coconut_match_check_0 and not ((issubclass)(tp, Wrapper)):  #34 (line in Coconut source)
                _coconut_match_check_0 = False  #34 (line in Coconut source)

            if _coconut_match_check_0:  #34 (line in Coconut source)

                    if TYPE_CHECKING:  #34 (line in Coconut source)
                        assert (issubclass)(tp, Wrapper)  #34 (line in Coconut source)
                    return _coconut_tail_call_of(tp)(s)  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                tp = _coconut_sentinel  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #35 (line in Coconut source)
                if _coconut_match_temp_12 is _coconut_sentinel:  #35 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut.globals().copy()  #35 (line in Coconut source)
                    _coconut_match_temp_13.update(_coconut.locals())  #35 (line in Coconut source)
                    if not TYPE_CHECKING:  #35 (line in Coconut source)
                        try:  #35 (line in Coconut source)
                            _coconut_match_temp_13["str"] = str  #35 (line in Coconut source)
                        except _coconut.NameError:  #35 (line in Coconut source)
                            pass  #35 (line in Coconut source)

                    _coconut_exec('_coconut_match_temp_12 = str', _coconut_match_temp_13)  #35 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_13["_coconut_match_temp_12"]  #35 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_12  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #35 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #35 (line in Coconut source)

            if _coconut_match_check_0:  #35 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("IsString", tp)  #35 (line in Coconut source)



        if _coconut_match_check_0 is False:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromString:', _coconut_match_args)  #23 (line in Coconut source)




__all__ = ["String", "lines", "words", "unlines", "unwords", "fromString", "IsString"]  #38 (line in Coconut source)
