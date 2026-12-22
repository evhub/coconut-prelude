#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f788a7b

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Data/Bitraversable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bitraversable: traversals over both arguments of a Bifunctor.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.instances import defines  #7 (line in Coconut source)
from prelude.base.instances import method  #7 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #9 (line in Coconut source)
from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    @_coconut_tco  #13 (line in Coconut source)
    def bitraverse(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #13 (line in Coconut source)
        """
    bitraverse :: Applicative f => (a -> f c) -> (b -> f d) -> t a b -> f (t c d)
    """  #13 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    @_coconut_tco  #13 (line in Coconut source)
    @_coconut_mark_as_match  #16 (line in Coconut source)
    def bitraverse(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #13 (line in Coconut source)
        """
    bitraverse :: Applicative f => (a -> f c) -> (b -> f d) -> t a b -> f (t c d)
    """  #13 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #13 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #13 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #13 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #13 (line in Coconut source)
        if TYPE_CHECKING:  #13 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #13 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #13 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #13 (line in Coconut source)
        if not _coconut_match_check_0:  #18 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #18 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #18 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #18 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #18 (line in Coconut source)
            if TYPE_CHECKING:  #18 (line in Coconut source)
                f = _coconut_sentinel  #18 (line in Coconut source)
                g = _coconut_sentinel  #18 (line in Coconut source)
                x = _coconut_sentinel  #18 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #18 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #18 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #18 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #18 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #18 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #18 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #18 (line in Coconut source)
                if not _coconut_match_kwargs:  #18 (line in Coconut source)
                    _coconut_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_match_check_0:  #18 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #18 (line in Coconut source)
                    f = _coconut_match_set_name_f  #18 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #18 (line in Coconut source)
                    g = _coconut_match_set_name_g  #18 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #18 (line in Coconut source)
                    x = _coconut_match_set_name_x  #18 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__bitraverse__")):  #18 (line in Coconut source)
                _coconut_match_check_0 = False  #18 (line in Coconut source)

            if _coconut_match_check_0:  #18 (line in Coconut source)

                    if TYPE_CHECKING:  #18 (line in Coconut source)
                        assert (defines)(x, "__bitraverse__")  #18 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__bitraverse__"))(f, g)  #18 (line in Coconut source)

        if not _coconut_match_check_0:  #19 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Left)):  #19 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #19 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #19 (line in Coconut source)
                if TYPE_CHECKING:  #19 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #19 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_sentinel  #19 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_sentinel  #19 (line in Coconut source)
                    _coconut_match_temp_5 = False  # type: _coconut.bool  #19 (line in Coconut source)
                    f = _coconut_sentinel  #19 (line in Coconut source)
                    a = _coconut_sentinel  #19 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #19 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #19 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2]  #19 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_6  #19 (line in Coconut source)
                    _coconut_match_temp_7 = Left  #19 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, _coconut_match_temp_7)):  #19 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #19 (line in Coconut source)
                        if not _coconut_match_kwargs:  #19 (line in Coconut source)
                            _coconut_match_check_0 = True  #19 (line in Coconut source)
                if _coconut_match_check_0:  #19 (line in Coconut source)
                    _coconut_match_check_0 = False  #19 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #19 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #19 (line in Coconut source)
                        if _coconut_match_temp_4:  #19 (line in Coconut source)
                            if TYPE_CHECKING:  #19 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_temp_3  #19 (line in Coconut source)
                            else:  #19 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_tuple_getitem(_coconut_match_temp_3, _coconut_all_fields)  #19 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) >= 1:  #19 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_8[0]  #19 (line in Coconut source)
                                _coconut_match_temp_9 = (_coconut.len(_coconut_match_temp_8) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_8) <= _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {}) and _coconut_match_temp_8[i] == _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_3, "__match_args__") else _coconut.len(_coconut_match_temp_8) == 1  #19 (line in Coconut source)
                                if _coconut_match_temp_9:  #19 (line in Coconut source)
                                    _coconut_match_check_0 = True  #19 (line in Coconut source)
                        if _coconut_match_check_0:  #19 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #19 (line in Coconut source)
                                a = _coconut_match_set_name_a  #19 (line in Coconut source)

                    if not _coconut_match_check_0:  #19 (line in Coconut source)
                        if not _coconut_match_temp_4:  #19 (line in Coconut source)
                            if TYPE_CHECKING:  #19 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_3, Left)  #19 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_self_match(Left, _coconut_match_temp_3)  #19 (line in Coconut source)
                            else:  #19 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_self_match(Left, _coconut_match_temp_3)  #19 (line in Coconut source)
                            _coconut_match_check_0 = True  #19 (line in Coconut source)
                        if _coconut_match_check_0:  #19 (line in Coconut source)
                            _coconut_match_check_0 = False  #19 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #19 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #19 (line in Coconut source)
                                if _coconut_match_temp_5:  #19 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_3  #19 (line in Coconut source)
                                    _coconut_match_check_0 = True  #19 (line in Coconut source)
                                if _coconut_match_check_0:  #19 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #19 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #19 (line in Coconut source)

                            if not _coconut_match_check_0:  #19 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #19 (line in Coconut source)
                                if not _coconut_match_temp_5:  #19 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #19 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_10) is not _coconut.tuple:  #19 (line in Coconut source)
                                        raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #19 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_10) < 1:  #19 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_10),))  #19 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut.getattr(_coconut_match_temp_3, _coconut_match_temp_10[0], _coconut_sentinel)  #19 (line in Coconut source)
                                    if _coconut_match_temp_11 is not _coconut_sentinel:  #19 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_11  #19 (line in Coconut source)
                                        _coconut_match_check_0 = True  #19 (line in Coconut source)
                                if _coconut_match_check_0:  #19 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #19 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #19 (line in Coconut source)




                if _coconut_match_check_0:  #19 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #19 (line in Coconut source)
                        f = _coconut_match_set_name_f  #19 (line in Coconut source)

            if _coconut_match_check_0:  #19 (line in Coconut source)

                    return fmap(Left, f(a))  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Right)):  #20 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #20 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #20 (line in Coconut source)
                if TYPE_CHECKING:  #20 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #20 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_sentinel  #20 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_sentinel  #20 (line in Coconut source)
                    _coconut_match_temp_14 = False  # type: _coconut.bool  #20 (line in Coconut source)
                    g = _coconut_sentinel  #20 (line in Coconut source)
                    b = _coconut_sentinel  #20 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #20 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #20 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #20 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_15  #20 (line in Coconut source)
                    _coconut_match_temp_16 = Right  #20 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, _coconut_match_temp_16)):  #20 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                if _coconut_match_check_0:  #20 (line in Coconut source)
                    _coconut_match_check_0 = False  #20 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                        if _coconut_match_temp_13:  #20 (line in Coconut source)
                            if TYPE_CHECKING:  #20 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_12  #20 (line in Coconut source)
                            else:  #20 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_match_temp_12, _coconut_all_fields)  #20 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_17) >= 1:  #20 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_17[0]  #20 (line in Coconut source)
                                _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_12, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #20 (line in Coconut source)
                                if _coconut_match_temp_18:  #20 (line in Coconut source)
                                    _coconut_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_match_check_0:  #20 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #20 (line in Coconut source)
                                b = _coconut_match_set_name_b  #20 (line in Coconut source)

                    if not _coconut_match_check_0:  #20 (line in Coconut source)
                        if not _coconut_match_temp_13:  #20 (line in Coconut source)
                            if TYPE_CHECKING:  #20 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_12, Right)  #20 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_self_match(Right, _coconut_match_temp_12)  #20 (line in Coconut source)
                            else:  #20 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_self_match(Right, _coconut_match_temp_12)  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_match_check_0:  #20 (line in Coconut source)
                            _coconut_match_check_0 = False  #20 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                                if _coconut_match_temp_14:  #20 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_12  #20 (line in Coconut source)
                                    _coconut_match_check_0 = True  #20 (line in Coconut source)
                                if _coconut_match_check_0:  #20 (line in Coconut source)
                                    if _coconut_match_set_name_b is not _coconut_sentinel:  #20 (line in Coconut source)
                                        b = _coconut_match_set_name_b  #20 (line in Coconut source)

                            if not _coconut_match_check_0:  #20 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                                if not _coconut_match_temp_14:  #20 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #20 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_19) is not _coconut.tuple:  #20 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #20 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_19) < 1:  #20 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #20 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut.getattr(_coconut_match_temp_12, _coconut_match_temp_19[0], _coconut_sentinel)  #20 (line in Coconut source)
                                    if _coconut_match_temp_20 is not _coconut_sentinel:  #20 (line in Coconut source)
                                        _coconut_match_set_name_b = _coconut_match_temp_20  #20 (line in Coconut source)
                                        _coconut_match_check_0 = True  #20 (line in Coconut source)
                                if _coconut_match_check_0:  #20 (line in Coconut source)
                                    if _coconut_match_set_name_b is not _coconut_sentinel:  #20 (line in Coconut source)
                                        b = _coconut_match_set_name_b  #20 (line in Coconut source)




                if _coconut_match_check_0:  #20 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #20 (line in Coconut source)
                        g = _coconut_match_set_name_g  #20 (line in Coconut source)

            if _coconut_match_check_0:  #20 (line in Coconut source)

                    return fmap(Right, g(b))  #20 (line in Coconut source)

        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #21 (line in Coconut source)
            _coconut_match_temp_21 = False  #21 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #21 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #21 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #21 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #21 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_sentinel  #21 (line in Coconut source)
            _coconut_match_set_name_init = _coconut_sentinel  #21 (line in Coconut source)
            if TYPE_CHECKING:  #21 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #21 (line in Coconut source)
                f = _coconut_sentinel  #21 (line in Coconut source)
                g = _coconut_sentinel  #21 (line in Coconut source)
                x = _coconut_sentinel  #21 (line in Coconut source)
                p = _coconut_sentinel  #21 (line in Coconut source)
                q = _coconut_sentinel  #21 (line in Coconut source)
                init = _coconut_sentinel  #21 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #21 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #21 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Iterable):  #21 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_22  #21 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_23  #21 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #21 (line in Coconut source)
                    _coconut_match_temp_21 = not (_coconut.isinstance(_coconut_match_temp_24, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)  #21 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_24)  #21 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_25) >= 2:  #21 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_25[-2]  #21 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_25[-1]  #21 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[:-2]  #21 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_26  #21 (line in Coconut source)
                        if not _coconut_match_kwargs:  #21 (line in Coconut source)
                            _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #21 (line in Coconut source)
                    f = _coconut_match_set_name_f  #21 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #21 (line in Coconut source)
                    g = _coconut_match_set_name_g  #21 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #21 (line in Coconut source)
                    x = _coconut_match_set_name_x  #21 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #21 (line in Coconut source)
                    p = _coconut_match_set_name_p  #21 (line in Coconut source)
                if _coconut_match_set_name_q is not _coconut_sentinel:  #21 (line in Coconut source)
                    q = _coconut_match_set_name_q  #21 (line in Coconut source)
                if _coconut_match_set_name_init is not _coconut_sentinel:  #21 (line in Coconut source)
                    init = _coconut_match_set_name_init  #21 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_plain_tuple(x)):  #21 (line in Coconut source)
                _coconut_match_check_0 = False  #21 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_21):  #21 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def bitraverse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #21 (line in Coconut source)

            if _coconut_match_check_0:  #21 (line in Coconut source)

                    if TYPE_CHECKING:  #21 (line in Coconut source)
                        assert _is_plain_tuple(x)  #21 (line in Coconut source)
                    return _coconut_tail_call_of(liftA2)(lambda c, d: (*init, c, d), f(p), g(q))  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #22 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #22 (line in Coconut source)
            if TYPE_CHECKING:  #22 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #22 (line in Coconut source)
                x = _coconut_sentinel  #22 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #22 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #22 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #22 (line in Coconut source)
                if not _coconut_match_kwargs:  #22 (line in Coconut source)
                    _coconut_match_check_0 = True  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #22 (line in Coconut source)
                    x = _coconut_match_set_name_x  #22 (line in Coconut source)

            if _coconut_match_check_0:  #22 (line in Coconut source)

                    raise TypeError("{_coconut_format_0} is not Bitraversable".format(_coconut_format_0=(type(x).__name__)))  #23 (line in Coconut source)



        if _coconut_match_check_0 is False:  #13 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bitraverse:', _coconut_match_args)  #13 (line in Coconut source)




@_coconut_tco  #26 (line in Coconut source)
def bisequenceA(x: T.Any) -> T.Any:  #26 (line in Coconut source)
    """
    bisequenceA :: Applicative f => t (f a) (f b) -> f (t a b)
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(ident, ident, x)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisequenceA)  #26 (line in Coconut source)


bisequence = bisequenceA  #33 (line in Coconut source)
bimapM = bitraverse  #34 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def bifor(x: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #37 (line in Coconut source)
    """
    bifor :: Applicative f => t a b -> (a -> f c) -> (b -> f d) -> f (t c d)
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(f, g, x)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifor)  #37 (line in Coconut source)


__all__ = ["bitraverse", "bisequenceA", "bisequence", "bimapM", "bifor"]  #44 (line in Coconut source)
