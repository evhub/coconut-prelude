#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14b0a948

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Data/Bifunctor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bifunctor: functors of two arguments, like pairs and Either.

Instances: Either, tuples of length >= 2 (mapping the last two
components), Const, and any type with a __bimap__(self, f, g) method.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #12 (line in Coconut source)


class Bifunctor(T.Protocol):  #15 (line in Coconut source)
    """
    class Bifunctor p where
        bimap :: (a -> b) -> (c -> d) -> p a c -> p b d
    """  #19 (line in Coconut source)
    def __bimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #20 (line in Coconut source)
        ...  #20 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #20 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def bimap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #23 (line in Coconut source)
        """
    bimap :: Bifunctor p => (a -> b) -> (c -> d) -> p a c -> p b d
    """  #23 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    @_coconut_mark_as_match  #26 (line in Coconut source)
    def bimap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """
    bimap :: Bifunctor p => (a -> b) -> (c -> d) -> p a c -> p b d
    """  #23 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #23 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #23 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #23 (line in Coconut source)
        if TYPE_CHECKING:  #23 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #23 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #23 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #28 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #28 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #28 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #28 (line in Coconut source)
            if TYPE_CHECKING:  #28 (line in Coconut source)
                f = _coconut_sentinel  #28 (line in Coconut source)
                g = _coconut_sentinel  #28 (line in Coconut source)
                x = _coconut_sentinel  #28 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #28 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #28 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #28 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #28 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #28 (line in Coconut source)
                    f = _coconut_match_set_name_f  #28 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #28 (line in Coconut source)
                    g = _coconut_match_set_name_g  #28 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #28 (line in Coconut source)
                    x = _coconut_match_set_name_x  #28 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__bimap__")):  #28 (line in Coconut source)
                _coconut_match_check_0 = False  #28 (line in Coconut source)

            if _coconut_match_check_0:  #28 (line in Coconut source)

                    if TYPE_CHECKING:  #28 (line in Coconut source)
                        assert (defines)(x, "__bimap__")  #28 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__bimap__"))(f, g)  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Left)):  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #29 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #29 (line in Coconut source)
                if TYPE_CHECKING:  #29 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #29 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_sentinel  #29 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_sentinel  #29 (line in Coconut source)
                    _coconut_match_temp_5 = False  # type: _coconut.bool  #29 (line in Coconut source)
                    f = _coconut_sentinel  #29 (line in Coconut source)
                    a = _coconut_sentinel  #29 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #29 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #29 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2]  #29 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_6  #29 (line in Coconut source)
                    _coconut_match_temp_7 = Left  #29 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, _coconut_match_temp_7)):  #29 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    _coconut_match_check_0 = False  #29 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #29 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #29 (line in Coconut source)
                        if _coconut_match_temp_4:  #29 (line in Coconut source)
                            if TYPE_CHECKING:  #29 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_temp_3  #29 (line in Coconut source)
                            else:  #29 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_tuple_getitem(_coconut_match_temp_3, _coconut_all_fields)  #29 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) >= 1:  #29 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_8[0]  #29 (line in Coconut source)
                                _coconut_match_temp_9 = (_coconut.len(_coconut_match_temp_8) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_8) <= _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {}) and _coconut_match_temp_8[i] == _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_3, "__match_args__") else _coconut.len(_coconut_match_temp_8) == 1  #29 (line in Coconut source)
                                if _coconut_match_temp_9:  #29 (line in Coconut source)
                                    _coconut_match_check_0 = True  #29 (line in Coconut source)
                        if _coconut_match_check_0:  #29 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #29 (line in Coconut source)
                                a = _coconut_match_set_name_a  #29 (line in Coconut source)

                    if not _coconut_match_check_0:  #29 (line in Coconut source)
                        if not _coconut_match_temp_4:  #29 (line in Coconut source)
                            if TYPE_CHECKING:  #29 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_3, Left)  #29 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_self_match(Left, _coconut_match_temp_3)  #29 (line in Coconut source)
                            else:  #29 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_self_match(Left, _coconut_match_temp_3)  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                        if _coconut_match_check_0:  #29 (line in Coconut source)
                            _coconut_match_check_0 = False  #29 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #29 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #29 (line in Coconut source)
                                if _coconut_match_temp_5:  #29 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_3  #29 (line in Coconut source)
                                    _coconut_match_check_0 = True  #29 (line in Coconut source)
                                if _coconut_match_check_0:  #29 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #29 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #29 (line in Coconut source)

                            if not _coconut_match_check_0:  #29 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #29 (line in Coconut source)
                                if not _coconut_match_temp_5:  #29 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #29 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_10) is not _coconut.tuple:  #29 (line in Coconut source)
                                        raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #29 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_10) < 1:  #29 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_10),))  #29 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut.getattr(_coconut_match_temp_3, _coconut_match_temp_10[0], _coconut_sentinel)  #29 (line in Coconut source)
                                    if _coconut_match_temp_11 is not _coconut_sentinel:  #29 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_11  #29 (line in Coconut source)
                                        _coconut_match_check_0 = True  #29 (line in Coconut source)
                                if _coconut_match_check_0:  #29 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #29 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #29 (line in Coconut source)




                if _coconut_match_check_0:  #29 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #29 (line in Coconut source)
                        f = _coconut_match_set_name_f  #29 (line in Coconut source)

            if _coconut_match_check_0:  #29 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(f(a))  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Right)):  #30 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #30 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #30 (line in Coconut source)
                if TYPE_CHECKING:  #30 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #30 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_sentinel  #30 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_sentinel  #30 (line in Coconut source)
                    _coconut_match_temp_14 = False  # type: _coconut.bool  #30 (line in Coconut source)
                    g = _coconut_sentinel  #30 (line in Coconut source)
                    b = _coconut_sentinel  #30 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #30 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #30 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #30 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_15  #30 (line in Coconut source)
                    _coconut_match_temp_16 = Right  #30 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, _coconut_match_temp_16)):  #30 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #30 (line in Coconut source)
                        if not _coconut_match_kwargs:  #30 (line in Coconut source)
                            _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    _coconut_match_check_0 = False  #30 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #30 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #30 (line in Coconut source)
                        if _coconut_match_temp_13:  #30 (line in Coconut source)
                            if TYPE_CHECKING:  #30 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_12  #30 (line in Coconut source)
                            else:  #30 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_match_temp_12, _coconut_all_fields)  #30 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_17) >= 1:  #30 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_17[0]  #30 (line in Coconut source)
                                _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_12, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #30 (line in Coconut source)
                                if _coconut_match_temp_18:  #30 (line in Coconut source)
                                    _coconut_match_check_0 = True  #30 (line in Coconut source)
                        if _coconut_match_check_0:  #30 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #30 (line in Coconut source)
                                b = _coconut_match_set_name_b  #30 (line in Coconut source)

                    if not _coconut_match_check_0:  #30 (line in Coconut source)
                        if not _coconut_match_temp_13:  #30 (line in Coconut source)
                            if TYPE_CHECKING:  #30 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_12, Right)  #30 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_self_match(Right, _coconut_match_temp_12)  #30 (line in Coconut source)
                            else:  #30 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_self_match(Right, _coconut_match_temp_12)  #30 (line in Coconut source)
                            _coconut_match_check_0 = True  #30 (line in Coconut source)
                        if _coconut_match_check_0:  #30 (line in Coconut source)
                            _coconut_match_check_0 = False  #30 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #30 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_sentinel  #30 (line in Coconut source)
                                if _coconut_match_temp_14:  #30 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_12  #30 (line in Coconut source)
                                    _coconut_match_check_0 = True  #30 (line in Coconut source)
                                if _coconut_match_check_0:  #30 (line in Coconut source)
                                    if _coconut_match_set_name_b is not _coconut_sentinel:  #30 (line in Coconut source)
                                        b = _coconut_match_set_name_b  #30 (line in Coconut source)

                            if not _coconut_match_check_0:  #30 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_sentinel  #30 (line in Coconut source)
                                if not _coconut_match_temp_14:  #30 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #30 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_19) is not _coconut.tuple:  #30 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #30 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_19) < 1:  #30 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #30 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut.getattr(_coconut_match_temp_12, _coconut_match_temp_19[0], _coconut_sentinel)  #30 (line in Coconut source)
                                    if _coconut_match_temp_20 is not _coconut_sentinel:  #30 (line in Coconut source)
                                        _coconut_match_set_name_b = _coconut_match_temp_20  #30 (line in Coconut source)
                                        _coconut_match_check_0 = True  #30 (line in Coconut source)
                                if _coconut_match_check_0:  #30 (line in Coconut source)
                                    if _coconut_match_set_name_b is not _coconut_sentinel:  #30 (line in Coconut source)
                                        b = _coconut_match_set_name_b  #30 (line in Coconut source)




                if _coconut_match_check_0:  #30 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #30 (line in Coconut source)
                        g = _coconut_match_set_name_g  #30 (line in Coconut source)

            if _coconut_match_check_0:  #30 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(g(b))  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #31 (line in Coconut source)
            _coconut_match_temp_21 = False  #31 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_init = _coconut_sentinel  #31 (line in Coconut source)
            if TYPE_CHECKING:  #31 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #31 (line in Coconut source)
                f = _coconut_sentinel  #31 (line in Coconut source)
                g = _coconut_sentinel  #31 (line in Coconut source)
                x = _coconut_sentinel  #31 (line in Coconut source)
                p = _coconut_sentinel  #31 (line in Coconut source)
                q = _coconut_sentinel  #31 (line in Coconut source)
                init = _coconut_sentinel  #31 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #31 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #31 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Iterable):  #31 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_22  #31 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_23  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #31 (line in Coconut source)
                    _coconut_match_temp_21 = not (_coconut.isinstance(_coconut_match_temp_24, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)  #31 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_24)  #31 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_25) >= 2:  #31 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_25[-2]  #31 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_25[-1]  #31 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[:-2]  #31 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_26  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #31 (line in Coconut source)
                    f = _coconut_match_set_name_f  #31 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #31 (line in Coconut source)
                    g = _coconut_match_set_name_g  #31 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #31 (line in Coconut source)
                    x = _coconut_match_set_name_x  #31 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #31 (line in Coconut source)
                    p = _coconut_match_set_name_p  #31 (line in Coconut source)
                if _coconut_match_set_name_q is not _coconut_sentinel:  #31 (line in Coconut source)
                    q = _coconut_match_set_name_q  #31 (line in Coconut source)
                if _coconut_match_set_name_init is not _coconut_sentinel:  #31 (line in Coconut source)
                    init = _coconut_match_set_name_init  #31 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_plain_tuple(x)):  #31 (line in Coconut source)
                _coconut_match_check_0 = False  #31 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_21):  #31 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def bimap:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #31 (line in Coconut source)

            if _coconut_match_check_0:  #31 (line in Coconut source)

                    if TYPE_CHECKING:  #31 (line in Coconut source)
                        assert _is_plain_tuple(x)  #31 (line in Coconut source)
                    return (*init, f(p), g(q))  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #32 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                x = _coconut_sentinel  #32 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #32 (line in Coconut source)
                    x = _coconut_match_set_name_x  #32 (line in Coconut source)

            if _coconut_match_check_0:  #32 (line in Coconut source)

                    raise TypeError("bimap: {_coconut_format_0} is not a Bifunctor".format(_coconut_format_0=(type(x).__name__)))  #33 (line in Coconut source)



        if _coconut_match_check_0 is False:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bimap:', _coconut_match_args)  #23 (line in Coconut source)




@_coconut_tco  #36 (line in Coconut source)
def first(f: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #36 (line in Coconut source)
    """
    first :: Bifunctor p => (a -> b) -> p a c -> p b c
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(f, ident, x)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def second(g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #43 (line in Coconut source)
    """
    second :: Bifunctor p => (b -> c) -> p a b -> p a c
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(ident, g, x)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(second)  #43 (line in Coconut source)


__all__ = ["Bifunctor", "bimap", "first", "second"]  #50 (line in Coconut source)
