#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d7ca821

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../prelude-source/Control/Monad/Zip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Zip: monads that can be zipped (lists, Maybe, Identity, and
types with a __mzipWith__(self, func, other) method).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #10 (line in Coconut source)
from prelude.base.classes import rebuild  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    @_coconut_tco  #14 (line in Coconut source)
    def mzipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #14 (line in Coconut source)
        """
    mzipWith :: MonadZip m => (a -> b -> c) -> m a -> m b -> m c
    """  #14 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    @_coconut_tco  #14 (line in Coconut source)
    @_coconut_mark_as_match  #17 (line in Coconut source)
    def mzipWith(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #14 (line in Coconut source)
        """
    mzipWith :: MonadZip m => (a -> b -> c) -> m a -> m b -> m c
    """  #14 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #14 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #14 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #14 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #14 (line in Coconut source)
        if TYPE_CHECKING:  #14 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #14 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #14 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #14 (line in Coconut source)
        if not _coconut_match_check_0:  #19 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #19 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #19 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #19 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_sentinel  #19 (line in Coconut source)
            if TYPE_CHECKING:  #19 (line in Coconut source)
                func = _coconut_sentinel  #19 (line in Coconut source)
                xs = _coconut_sentinel  #19 (line in Coconut source)
                ys = _coconut_sentinel  #19 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #19 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #19 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #19 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #19 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #19 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #19 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_2  #19 (line in Coconut source)
                if not _coconut_match_kwargs:  #19 (line in Coconut source)
                    _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #19 (line in Coconut source)
                    func = _coconut_match_set_name_func  #19 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #19 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #19 (line in Coconut source)
                if _coconut_match_set_name_ys is not _coconut_sentinel:  #19 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #19 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(xs, "__mzipWith__")):  #19 (line in Coconut source)
                _coconut_match_check_0 = False  #19 (line in Coconut source)

            if _coconut_match_check_0:  #19 (line in Coconut source)

                    if TYPE_CHECKING:  #19 (line in Coconut source)
                        assert (defines)(xs, "__mzipWith__")  #19 (line in Coconut source)
                    return _coconut_tail_call_of(method(xs, "__mzipWith__"))(func, ys)  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Just)) and (_coconut.isinstance(_coconut_match_args[2], Just)):  #20 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #20 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #20 (line in Coconut source)
                if TYPE_CHECKING:  #20 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #20 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_sentinel  #20 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_sentinel  #20 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_sentinel  #20 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_sentinel  #20 (line in Coconut source)
                    _coconut_match_temp_7 = False  # type: _coconut.bool  #20 (line in Coconut source)
                    _coconut_match_temp_8 = False  # type: _coconut.bool  #20 (line in Coconut source)
                    func = _coconut_sentinel  #20 (line in Coconut source)
                    x = _coconut_sentinel  #20 (line in Coconut source)
                    y = _coconut_sentinel  #20 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #20 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #20 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #20 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #20 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_9  #20 (line in Coconut source)
                    _coconut_match_temp_10 = Just  #20 (line in Coconut source)
                    _coconut_match_temp_11 = Just  #20 (line in Coconut source)
                    if ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, _coconut_match_temp_10))) and ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, _coconut_match_temp_11))):  #20 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_10, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_10)  #20 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                if _coconut_match_check_0:  #20 (line in Coconut source)
                    _coconut_match_check_0 = False  #20 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #20 (line in Coconut source)
                        if _coconut_match_temp_5:  #20 (line in Coconut source)
                            if TYPE_CHECKING:  #20 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_3  #20 (line in Coconut source)
                            else:  #20 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_tuple_getitem(_coconut_match_temp_3, _coconut_all_fields)  #20 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) >= 1:  #20 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_12[0]  #20 (line in Coconut source)
                                _coconut_match_temp_13 = (_coconut.len(_coconut_match_temp_12) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_12) <= _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {}) and _coconut_match_temp_12[i] == _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_3, "__match_args__") else _coconut.len(_coconut_match_temp_12) == 1  #20 (line in Coconut source)
                                if _coconut_match_temp_13:  #20 (line in Coconut source)
                                    _coconut_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_match_check_0:  #20 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #20 (line in Coconut source)
                                x = _coconut_match_set_name_x  #20 (line in Coconut source)

                    if not _coconut_match_check_0:  #20 (line in Coconut source)
                        if not _coconut_match_temp_5:  #20 (line in Coconut source)
                            if TYPE_CHECKING:  #20 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_3, Just)  #20 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_3)  #20 (line in Coconut source)
                            else:  #20 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_3)  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_match_check_0:  #20 (line in Coconut source)
                            _coconut_match_check_0 = False  #20 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #20 (line in Coconut source)
                                if _coconut_match_temp_7:  #20 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_3  #20 (line in Coconut source)
                                    _coconut_match_check_0 = True  #20 (line in Coconut source)
                                if _coconut_match_check_0:  #20 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #20 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #20 (line in Coconut source)

                            if not _coconut_match_check_0:  #20 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #20 (line in Coconut source)
                                if not _coconut_match_temp_7:  #20 (line in Coconut source)
                                    _coconut_match_temp_14 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #20 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_14) is not _coconut.tuple:  #20 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #20 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_14) < 1:  #20 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_14),))  #20 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_3, _coconut_match_temp_14[0], _coconut_sentinel)  #20 (line in Coconut source)
                                    if _coconut_match_temp_15 is not _coconut_sentinel:  #20 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_15  #20 (line in Coconut source)
                                        _coconut_match_check_0 = True  #20 (line in Coconut source)
                                if _coconut_match_check_0:  #20 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #20 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #20 (line in Coconut source)




                if _coconut_match_check_0:  #20 (line in Coconut source)
                    _coconut_match_check_0 = False  #20 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #20 (line in Coconut source)
                        if _coconut_match_temp_6:  #20 (line in Coconut source)
                            if TYPE_CHECKING:  #20 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_4  #20 (line in Coconut source)
                            else:  #20 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_tuple_getitem(_coconut_match_temp_4, _coconut_all_fields)  #20 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_16) >= 1:  #20 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_16[0]  #20 (line in Coconut source)
                                _coconut_match_temp_17 = (_coconut.len(_coconut_match_temp_16) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_16) <= _coconut.len(_coconut.getattr(_coconut_match_temp_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_4, "_coconut_data_defaults", {}) and _coconut_match_temp_16[i] == _coconut.getattr(_coconut_match_temp_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_4, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_4, "__match_args__") else _coconut.len(_coconut_match_temp_16) == 1  #20 (line in Coconut source)
                                if _coconut_match_temp_17:  #20 (line in Coconut source)
                                    _coconut_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_match_check_0:  #20 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #20 (line in Coconut source)
                                y = _coconut_match_set_name_y  #20 (line in Coconut source)

                    if not _coconut_match_check_0:  #20 (line in Coconut source)
                        if not _coconut_match_temp_6:  #20 (line in Coconut source)
                            if TYPE_CHECKING:  #20 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_4, Just)  #20 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_self_match(Just, _coconut_match_temp_4)  #20 (line in Coconut source)
                            else:  #20 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_self_match(Just, _coconut_match_temp_4)  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_match_check_0:  #20 (line in Coconut source)
                            _coconut_match_check_0 = False  #20 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #20 (line in Coconut source)
                                if _coconut_match_temp_8:  #20 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_4  #20 (line in Coconut source)
                                    _coconut_match_check_0 = True  #20 (line in Coconut source)
                                if _coconut_match_check_0:  #20 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #20 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #20 (line in Coconut source)

                            if not _coconut_match_check_0:  #20 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #20 (line in Coconut source)
                                if not _coconut_match_temp_8:  #20 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #20 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_18) is not _coconut.tuple:  #20 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #20 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_18) < 1:  #20 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_18),))  #20 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut.getattr(_coconut_match_temp_4, _coconut_match_temp_18[0], _coconut_sentinel)  #20 (line in Coconut source)
                                    if _coconut_match_temp_19 is not _coconut_sentinel:  #20 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_19  #20 (line in Coconut source)
                                        _coconut_match_check_0 = True  #20 (line in Coconut source)
                                if _coconut_match_check_0:  #20 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #20 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #20 (line in Coconut source)




                if _coconut_match_check_0:  #20 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #20 (line in Coconut source)
                        func = _coconut_match_set_name_func  #20 (line in Coconut source)

            if _coconut_match_check_0:  #20 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(func(x, y))  #20 (line in Coconut source)

        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #21 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #21 (line in Coconut source)
            if TYPE_CHECKING:  #21 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #21 (line in Coconut source)
                xs = _coconut_sentinel  #21 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs):  #21 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #21 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, Maybe):  #21 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_20  #21 (line in Coconut source)
                    if not _coconut_match_kwargs:  #21 (line in Coconut source)
                        _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #21 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #21 (line in Coconut source)

            if _coconut_match_check_0:  #21 (line in Coconut source)

                    return nothing  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Identity)) and (_coconut.isinstance(_coconut_match_args[2], Identity)):  #22 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #22 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #22 (line in Coconut source)
                if TYPE_CHECKING:  #22 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #22 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_sentinel  #22 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_sentinel  #22 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_sentinel  #22 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_sentinel  #22 (line in Coconut source)
                    _coconut_match_temp_25 = False  # type: _coconut.bool  #22 (line in Coconut source)
                    _coconut_match_temp_26 = False  # type: _coconut.bool  #22 (line in Coconut source)
                    func = _coconut_sentinel  #22 (line in Coconut source)
                    x = _coconut_sentinel  #22 (line in Coconut source)
                    y = _coconut_sentinel  #22 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #22 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #22 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #22 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2]  #22 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_27  #22 (line in Coconut source)
                    _coconut_match_temp_28 = Identity  #22 (line in Coconut source)
                    _coconut_match_temp_29 = Identity  #22 (line in Coconut source)
                    if ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, _coconut_match_temp_28))) and ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, _coconut_match_temp_29))):  #22 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_28, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_28)  #22 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #22 (line in Coconut source)
                        if not _coconut_match_kwargs:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                if _coconut_match_check_0:  #22 (line in Coconut source)
                    _coconut_match_check_0 = False  #22 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #22 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #22 (line in Coconut source)
                        if _coconut_match_temp_23:  #22 (line in Coconut source)
                            if TYPE_CHECKING:  #22 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_temp_21  #22 (line in Coconut source)
                            else:  #22 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_tuple_getitem(_coconut_match_temp_21, _coconut_all_fields)  #22 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_30) >= 1:  #22 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_30[0]  #22 (line in Coconut source)
                                _coconut_match_temp_31 = (_coconut.len(_coconut_match_temp_30) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_21, "_coconut_data_defaults", {}) and _coconut_match_temp_30[i] == _coconut.getattr(_coconut_match_temp_21, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_21, "__match_args__") else _coconut.len(_coconut_match_temp_30) == 1  #22 (line in Coconut source)
                                if _coconut_match_temp_31:  #22 (line in Coconut source)
                                    _coconut_match_check_0 = True  #22 (line in Coconut source)
                        if _coconut_match_check_0:  #22 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #22 (line in Coconut source)
                                x = _coconut_match_set_name_x  #22 (line in Coconut source)

                    if not _coconut_match_check_0:  #22 (line in Coconut source)
                        if not _coconut_match_temp_23:  #22 (line in Coconut source)
                            if TYPE_CHECKING:  #22 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_21, Identity)  #22 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_self_match(Identity, _coconut_match_temp_21)  #22 (line in Coconut source)
                            else:  #22 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_self_match(Identity, _coconut_match_temp_21)  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                        if _coconut_match_check_0:  #22 (line in Coconut source)
                            _coconut_match_check_0 = False  #22 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #22 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #22 (line in Coconut source)
                                if _coconut_match_temp_25:  #22 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_21  #22 (line in Coconut source)
                                    _coconut_match_check_0 = True  #22 (line in Coconut source)
                                if _coconut_match_check_0:  #22 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #22 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #22 (line in Coconut source)

                            if not _coconut_match_check_0:  #22 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #22 (line in Coconut source)
                                if not _coconut_match_temp_25:  #22 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut.getattr(Identity, '__match_args__', ())  # type: _coconut.typing.Any  #22 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_32) is not _coconut.tuple:  #22 (line in Coconut source)
                                        raise _coconut.TypeError("Identity.__match_args__ must be a tuple")  #22 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_32) < 1:  #22 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Identity' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #22 (line in Coconut source)
                                    _coconut_match_temp_33 = _coconut.getattr(_coconut_match_temp_21, _coconut_match_temp_32[0], _coconut_sentinel)  #22 (line in Coconut source)
                                    if _coconut_match_temp_33 is not _coconut_sentinel:  #22 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_33  #22 (line in Coconut source)
                                        _coconut_match_check_0 = True  #22 (line in Coconut source)
                                if _coconut_match_check_0:  #22 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #22 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #22 (line in Coconut source)




                if _coconut_match_check_0:  #22 (line in Coconut source)
                    _coconut_match_check_0 = False  #22 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #22 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #22 (line in Coconut source)
                        if _coconut_match_temp_24:  #22 (line in Coconut source)
                            if TYPE_CHECKING:  #22 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_22  #22 (line in Coconut source)
                            else:  #22 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_tuple_getitem(_coconut_match_temp_22, _coconut_all_fields)  #22 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_34) >= 1:  #22 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_34[0]  #22 (line in Coconut source)
                                _coconut_match_temp_35 = (_coconut.len(_coconut_match_temp_34) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_34) <= _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_22, "_coconut_data_defaults", {}) and _coconut_match_temp_34[i] == _coconut.getattr(_coconut_match_temp_22, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_22, "__match_args__") else _coconut.len(_coconut_match_temp_34) == 1  #22 (line in Coconut source)
                                if _coconut_match_temp_35:  #22 (line in Coconut source)
                                    _coconut_match_check_0 = True  #22 (line in Coconut source)
                        if _coconut_match_check_0:  #22 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #22 (line in Coconut source)
                                y = _coconut_match_set_name_y  #22 (line in Coconut source)

                    if not _coconut_match_check_0:  #22 (line in Coconut source)
                        if not _coconut_match_temp_24:  #22 (line in Coconut source)
                            if TYPE_CHECKING:  #22 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_22, Identity)  #22 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_self_match(Identity, _coconut_match_temp_22)  #22 (line in Coconut source)
                            else:  #22 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_self_match(Identity, _coconut_match_temp_22)  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                        if _coconut_match_check_0:  #22 (line in Coconut source)
                            _coconut_match_check_0 = False  #22 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #22 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #22 (line in Coconut source)
                                if _coconut_match_temp_26:  #22 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_22  #22 (line in Coconut source)
                                    _coconut_match_check_0 = True  #22 (line in Coconut source)
                                if _coconut_match_check_0:  #22 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #22 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #22 (line in Coconut source)

                            if not _coconut_match_check_0:  #22 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #22 (line in Coconut source)
                                if not _coconut_match_temp_26:  #22 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut.getattr(Identity, '__match_args__', ())  # type: _coconut.typing.Any  #22 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_36) is not _coconut.tuple:  #22 (line in Coconut source)
                                        raise _coconut.TypeError("Identity.__match_args__ must be a tuple")  #22 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_36) < 1:  #22 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Identity' only supports %s)" % (_coconut.len(_coconut_match_temp_36),))  #22 (line in Coconut source)
                                    _coconut_match_temp_37 = _coconut.getattr(_coconut_match_temp_22, _coconut_match_temp_36[0], _coconut_sentinel)  #22 (line in Coconut source)
                                    if _coconut_match_temp_37 is not _coconut_sentinel:  #22 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_37  #22 (line in Coconut source)
                                        _coconut_match_check_0 = True  #22 (line in Coconut source)
                                if _coconut_match_check_0:  #22 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #22 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #22 (line in Coconut source)




                if _coconut_match_check_0:  #22 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #22 (line in Coconut source)
                        func = _coconut_match_set_name_func  #22 (line in Coconut source)

            if _coconut_match_check_0:  #22 (line in Coconut source)

                    return _coconut_tail_call_of(Identity)(func(x, y))  #22 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #23 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #23 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #23 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_sentinel  #23 (line in Coconut source)
            if TYPE_CHECKING:  #23 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #23 (line in Coconut source)
                func = _coconut_sentinel  #23 (line in Coconut source)
                xs = _coconut_sentinel  #23 (line in Coconut source)
                ys = _coconut_sentinel  #23 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #23 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #23 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #23 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #23 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_39, (list, tuple, str)):  #23 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_38  #23 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_39  #23 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_40  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_0 = True  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #23 (line in Coconut source)
                    func = _coconut_match_set_name_func  #23 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #23 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #23 (line in Coconut source)
                if _coconut_match_set_name_ys is not _coconut_sentinel:  #23 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #23 (line in Coconut source)

            if _coconut_match_check_0:  #23 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(xs, (func(x, y) for x, y in zip(xs, ys)))  #23 (line in Coconut source)

        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #24 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #24 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #24 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_sentinel  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #24 (line in Coconut source)
                func = _coconut_sentinel  #24 (line in Coconut source)
                xs = _coconut_sentinel  #24 (line in Coconut source)
                ys = _coconut_sentinel  #24 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #24 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #24 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #24 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_41  #24 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_42  #24 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_43  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_match_check_0:  #24 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #24 (line in Coconut source)
                    func = _coconut_match_set_name_func  #24 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #24 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #24 (line in Coconut source)
                if _coconut_match_set_name_ys is not _coconut_sentinel:  #24 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #24 (line in Coconut source)

            if _coconut_match_check_0:  #24 (line in Coconut source)

                    return map(func, xs, ys)  #24 (line in Coconut source)



        if _coconut_match_check_0 is False:  #14 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mzipWith:', _coconut_match_args)  #14 (line in Coconut source)




@_coconut_tco  #27 (line in Coconut source)
def mzip(xs: T.Any, ys: T.Any) -> T.Any:  #27 (line in Coconut source)
    """
    mzip :: MonadZip m => m a -> m b -> m (a, b)
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(mzipWith)(lambda x, y: (x, y), xs, ys)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzip)  #27 (line in Coconut source)


def munzip(xys: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #34 (line in Coconut source)
    """
    munzip :: MonadZip m => m (a, b) -> (m a, m b)
    """  #37 (line in Coconut source)
    from prelude.base.classes import fmap  #38 (line in Coconut source)
    return (fmap(_coconut.operator.itemgetter((0)), xys), fmap(_coconut.operator.itemgetter((1)), xys))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(munzip)  #34 (line in Coconut source)


__all__ = ["mzipWith", "mzip", "munzip"]  #42 (line in Coconut source)
