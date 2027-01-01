#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63494ada

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/base/enum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Enum and Bounded type classes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.deriving import Bounded  #9 (line in Coconut source)
from prelude.base.deriving import Enum  #9 (line in Coconut source)
from prelude.typevars import TypeForm  #10 (line in Coconut source)


def _type_of(x: T.Any) -> type:  #13 (line in Coconut source)
    return x if (_coconut.isinstance)(x, type) else type(x)  #14 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #13 (line in Coconut source)


def _is_fractional(x: T.Any) -> bool:  #17 (line in Coconut source)
    # (Data.Fixed's numbers are Rationals, but enumerate by their precision)
    return (issubclass)(_type_of(x), (float, _Fraction)) and not (defines)(x, "__fromEnum__")  #19 (line in Coconut source)


# Bounded:

#: the bounds of Haskell's (64-bit) Int, used as the bounds of int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_fractional)  #17 (line in Coconut source)


INT_MIN_BOUND: int = -2**63  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
INT_MAX_BOUND: int = 2**63 - 1  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)


def _is_subtype(x: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #29 (line in Coconut source)
    return (issubclass)(_type_of(x), classes)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #29 (line in Coconut source)


def _is_unit(x: T.Any) -> bool:  #33 (line in Coconut source)
    return x is None or x is type(None)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unit)  #33 (line in Coconut source)


def _tuple_value(x: T.Any) -> bool:  #37 (line in Coconut source)
    return type(x) is tuple  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_value)  #37 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
    @_coconut.typing.overload  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def minBound(x: TypeForm[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #41 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #41 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #41 (line in Coconut source)
    @_coconut.typing.overload  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def minBound(x: T.Any) -> T.Any:  #41 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #41 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def minBound(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #41 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('0 x')  #41 (line in Coconut source)
    def minBound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #41 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)
                if (defines)(x, "__minBound__"):  #49 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__minBound__"))()  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)
                if _is_subtype(x, bool):  #50 (line in Coconut source)

                    return False  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
                if _is_subtype(x, int):  #51 (line in Coconut source)

                    return INT_MIN_BOUND  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #52 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)
                if _is_subtype(x, str):  #52 (line in Coconut source)

                    return "\x00"  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_4):  #53 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)

                return None  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_5):  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)

                return tuple((minBound(y) for y in x))  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)

                raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def minBound[A]', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




if TYPE_CHECKING:  #59 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)
    @_coconut.typing.overload  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def maxBound(x: TypeForm[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #59 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #59 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #59 (line in Coconut source)
    @_coconut.typing.overload  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def maxBound(x: T.Any) -> T.Any:  #59 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #59 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def maxBound(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #59 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    @_coconut_match_params('0 x')  #59 (line in Coconut source)
    def maxBound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #59 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #59 (line in Coconut source)
        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)
                if (defines)(x, "__maxBound__"):  #67 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__maxBound__"))()  #67 (line in Coconut source)
                else:  #67 (line in Coconut source)
                    _coconut_match_check_1 = False  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)
                if _is_subtype(x, bool):  #68 (line in Coconut source)

                    return True  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut_match_check_1 = False  #68 (line in Coconut source)

        if not _coconut_match_check_1:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)
                if _is_subtype(x, int):  #69 (line in Coconut source)

                    return INT_MAX_BOUND  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_1 = False  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                if _is_subtype(x, str):  #70 (line in Coconut source)

                    return "\U0010ffff"  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_1 = False  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_11):  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)

                return None  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_12):  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)

                return tuple((maxBound(y) for y in x))  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)

                raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #74 (line in Coconut source)


        # Enum:



        if _coconut_match_check_1 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maxBound[A]', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def fromEnum(x: T.Any) -> int:  #80 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #80 (line in Coconut source)

        _coconut_case_x_0 = x  #86 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__fromEnum__"):  #86 (line in Coconut source)
            return method(_coconut_case_x_0, "__fromEnum__")()  #86 (line in Coconut source)
        if _coconut.isinstance(x, str):  #87 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #87 (line in Coconut source)
            return ord(_coconut_case_x_1)  #87 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #88 (line in Coconut source)
        if _coconut_case_x_2 is None or _coconut_case_x_2 == ():  #88 (line in Coconut source)
            return 0  #88 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #89 (line in Coconut source)
        return int(_coconut_case_x_3)  #89 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #80 (line in Coconut source)
    def fromEnum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #80 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_2:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_2 = True  #86 (line in Coconut source)
            if _coconut_match_check_2:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
                if (defines)(x, "__fromEnum__"):  #86 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__fromEnum__"))()  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut_match_check_2 = False  #86 (line in Coconut source)

        if not _coconut_match_check_2:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, str):  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_2 = True  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)

                return ord(x)  #87 (line in Coconut source)

        if not _coconut_match_check_2:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_2 = True  #88 (line in Coconut source)
            if _coconut_match_check_2:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                if x is None or x == ():  #88 (line in Coconut source)

                    return 0  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_2 = False  #88 (line in Coconut source)

        if not _coconut_match_check_2:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_2 = True  #89 (line in Coconut source)
            if _coconut_match_check_2:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)

                return int(x)  #89 (line in Coconut source)



        if _coconut_match_check_2 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEnum', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




if not TYPE_CHECKING:  #100 (line in Coconut source)
    def _coconut_match_default_0():  #100 (line in Coconut source)
        return int  #100 (line in Coconut source)
if not TYPE_CHECKING:  #101 (line in Coconut source)
    def _coconut_match_default_1():  #101 (line in Coconut source)
        return int  #101 (line in Coconut source)
if not TYPE_CHECKING:  #102 (line in Coconut source)
    def _coconut_match_default_2():  #102 (line in Coconut source)
        return int  #102 (line in Coconut source)
if not TYPE_CHECKING:  #103 (line in Coconut source)
    def _coconut_match_default_3():  #103 (line in Coconut source)
        return int  #103 (line in Coconut source)
if not TYPE_CHECKING:  #104 (line in Coconut source)
    def _coconut_match_default_4():  #104 (line in Coconut source)
        return int  #104 (line in Coconut source)
if not TYPE_CHECKING:  #111 (line in Coconut source)
    def _coconut_match_default_5():  #111 (line in Coconut source)
        return int  #111 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def toEnum(n: int, typ: T.Any=_coconut.typing.cast(_coconut.typing.Any, ...)) -> T.Any:  #92 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #92 (line in Coconut source)

        _coconut_case_typ_0 = typ  #100 (line in Coconut source)
        if (defines)(_coconut_case_typ_0, "__toEnum__"):  #100 (line in Coconut source)
            return method(_coconut_case_typ_0, "__toEnum__")(n)  #100 (line in Coconut source)
        _coconut_case_typ_1 = _coconut_sentinel  #101 (line in Coconut source)
        if _is_subtype(_coconut_case_typ_1, bool) and n in (0, 1):  #101 (line in Coconut source)
            return bool(n)  #101 (line in Coconut source)
        _coconut_case_typ_2 = _coconut_sentinel  #102 (line in Coconut source)
        if _is_subtype(_coconut_case_typ_2, str):  #102 (line in Coconut source)
            return chr(n)  #102 (line in Coconut source)
        if n == 0:  #103 (line in Coconut source)
            _coconut_case_typ_3 = _coconut_sentinel  #103 (line in Coconut source)
            if _is_unit(_coconut_case_typ_3):  #103 (line in Coconut source)
                return None  #103 (line in Coconut source)
        _coconut_case_typ_4 = _coconut_sentinel  #104 (line in Coconut source)
        if _is_subtype(_coconut_case_typ_4, bool) or _is_unit(_coconut_case_typ_4):  #104 (line in Coconut source)
            raise ValueError(  #105 (line in Coconut source)
                "toEnum: bad argument "  #106 (line in Coconut source)
                + repr(n)  #107 (line in Coconut source)
                + " for "  #108 (line in Coconut source)
                + ("Bool" if _is_subtype(_coconut_case_typ_4, bool) else "()"))  #109 (line in Coconut source)
        _coconut_case_typ_5 = _coconut_sentinel  #111 (line in Coconut source)
        return _type_of(_coconut_case_typ_5)(n)  #111 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('0 n, typ=...', {"n": 'int', "typ": 'T.Any', "return": 'T.Any'})  #92 (line in Coconut source)
    def toEnum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #92 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_3:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #100 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #100 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_18  #100 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_19 is _coconut_sentinel:  #100 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_default_0()  #100 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_19  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_3 = True  #100 (line in Coconut source)
            if _coconut_match_check_3:  #100 (line in Coconut source)
                n = _coconut_match_set_name_n  #100 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #100 (line in Coconut source)
                if (defines)(typ, "__toEnum__"):  #100 (line in Coconut source)

                    return _coconut_tail_call_of(method(typ, "__toEnum__"))(n)  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut_match_check_3 = False  #100 (line in Coconut source)

        if not _coconut_match_check_3:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #101 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_20  #101 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_sentinel:  #101 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_default_1()  #101 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_21  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_3 = True  #101 (line in Coconut source)
            if _coconut_match_check_3:  #101 (line in Coconut source)
                n = _coconut_match_set_name_n  #101 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #101 (line in Coconut source)
                if _is_subtype(typ, bool) and n in (0, 1):  #101 (line in Coconut source)

                    return bool(n)  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_3 = False  #101 (line in Coconut source)

        if not _coconut_match_check_3:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #102 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_22  #102 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_sentinel:  #102 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_default_2()  #102 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_23  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_3 = True  #102 (line in Coconut source)
            if _coconut_match_check_3:  #102 (line in Coconut source)
                n = _coconut_match_set_name_n  #102 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #102 (line in Coconut source)
                if _is_subtype(typ, str):  #102 (line in Coconut source)

                    return chr(n)  #102 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut_match_check_3 = False  #102 (line in Coconut source)

        if not _coconut_match_check_3:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #103 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #103 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_24 is _coconut_sentinel:  #103 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_default_3()  #103 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_24  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_3 = True  #103 (line in Coconut source)
            if _coconut_match_check_3:  #103 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #103 (line in Coconut source)
                if _is_unit(typ):  #103 (line in Coconut source)

                    return None  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_3 = False  #103 (line in Coconut source)

        if not _coconut_match_check_3:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #104 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_25  #104 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_sentinel:  #104 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_default_4()  #104 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_26  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_3 = True  #104 (line in Coconut source)
            if _coconut_match_check_3:  #104 (line in Coconut source)
                n = _coconut_match_set_name_n  #104 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #104 (line in Coconut source)
                if _is_subtype(typ, bool) or _is_unit(typ):  #104 (line in Coconut source)

                    raise ValueError(  #105 (line in Coconut source)
                        "toEnum: bad argument "  #106 (line in Coconut source)
                        + repr(n)  #107 (line in Coconut source)
                        + " for "  #108 (line in Coconut source)
                        + ("Bool" if _is_subtype(typ, bool) else "()"))  #109 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_3 = False  #104 (line in Coconut source)

        if not _coconut_match_check_3:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #111 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_27  #111 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_28 is _coconut_sentinel:  #111 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_default_5()  #111 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_28  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_3 = True  #111 (line in Coconut source)
            if _coconut_match_check_3:  #111 (line in Coconut source)
                n = _coconut_match_set_name_n  #111 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #111 (line in Coconut source)

                return _coconut_tail_call_of(_type_of(typ))(n)  #111 (line in Coconut source)



        if _coconut_match_check_3 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toEnum', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _is_enum(x: T.Any) -> bool:  #114 (line in Coconut source)
    """Whether x (a value or a type) is an Enum through __toEnum__, as derived ones are."""  #115 (line in Coconut source)
    return _coconut_tail_call_of((defines))(x, "__toEnum__")  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enum)  #114 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _is_bounded_enum(x: T.Any) -> bool:  #119 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        return _is_enum(x) and (defines)(x, "__minBound__")  #120 (line in Coconut source)
    else:  #120 (line in Coconut source)
        _coconut_tail_operand_0 = _is_enum(x)  #120 (line in Coconut source)
        if not _coconut_tail_operand_0:  #120 (line in Coconut source)
            return _coconut_tail_operand_0  #120 (line in Coconut source)
        return _coconut_tail_call_of((defines))(x, "__minBound__")  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bounded_enum)  #119 (line in Coconut source)


def _bounds(x: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #123 (line in Coconut source)
    """The fromEnum of the bounds of a bounded, non-numeric Enum (one that isn't Bounded, like Data.Time's Day, has none)."""  #124 (line in Coconut source)
    return (  #125 (line in Coconut source)
        (fromEnum(minBound(x)), fromEnum(maxBound(x)))  #126 (line in Coconut source)
        if _is_bounded_enum(x) or (_coconut.isinstance)(x, (bool, str))  #127 (line in Coconut source)
        else None)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #123 (line in Coconut source)


def _to_enum_like(x: T.Any) -> _coconut.typing.Callable[[int], T.Any]:  #132 (line in Coconut source)
    """toEnum for the type of x."""  #133 (line in Coconut source)
    return _coconut_complex_partial(toEnum, {1: type(x)}, 2, ())  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_enum_like)  #132 (line in Coconut source)


def _is_number(x: T.Any) -> bool:  #137 (line in Coconut source)
    return ((isinstance)(x, (int, float, _Fraction))  #138 (line in Coconut source)
        and not (_coconut.isinstance)(x, bool) and  #139 (line in Coconut source)
        not (defines)(x, "__fromEnum__"))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #137 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def succ(x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #144 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #144 (line in Coconut source)

        if (defines)(x, "__succ__"):  # type: ignore  #149 (line in Coconut source)
            return method(x, "__succ__")()  # type: ignore  #149 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #150 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  # type: ignore  #150 (line in Coconut source)
            return _coconut_case_x_4 + 1  # type: ignore  #150 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  # type: ignore  #151 (line in Coconut source)
        if _bounds(_coconut_case_x_5) is not None and fromEnum(_coconut_case_x_5) >= _bounds(_coconut_case_x_5)[1]:  # type: ignore  #151 (line in Coconut source)
            raise ValueError("succ: bad argument " + repr(_coconut_case_x_5))  #152 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #153 (line in Coconut source)
        return _to_enum_like(_coconut_case_x_6)(fromEnum(_coconut_case_x_6) + 1)  #153 (line in Coconut source)


else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('0 x')  #144 (line in Coconut source)
    def succ(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #144 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
        if not _coconut_match_check_4:  # type: ignore  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #149 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  # type: ignore  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #149 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #149 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #149 (line in Coconut source)
                if (defines)(x, "__succ__"):  # type: ignore  #149 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__succ__"))()  # type: ignore  #149 (line in Coconut source)
                else:  # type: ignore  #149 (line in Coconut source)
                    _coconut_match_check_4 = False  # type: ignore  #149 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #150 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #150 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_30):  # type: ignore  #150 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  # type: ignore  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #150 (line in Coconut source)
                        _coconut_match_check_4 = True  # type: ignore  #150 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #150 (line in Coconut source)

                return x + 1  # type: ignore  #150 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #151 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  # type: ignore  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #151 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #151 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #151 (line in Coconut source)
                if _bounds(x) is not None and fromEnum(x) >= _bounds(x)[1]:  # type: ignore  #151 (line in Coconut source)

                    raise ValueError("succ: bad argument " + repr(x))  #152 (line in Coconut source)
                else:  # type: ignore  #151 (line in Coconut source)
                    _coconut_match_check_4 = False  # type: ignore  #151 (line in Coconut source)

        if not _coconut_match_check_4:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_4 = True  #153 (line in Coconut source)
            if _coconut_match_check_4:  #153 (line in Coconut source)
                x = _coconut_match_set_name_x  #153 (line in Coconut source)

                return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) + 1)  #153 (line in Coconut source)



        if _coconut_match_check_4 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def succ[A]', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




if TYPE_CHECKING:  #156 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def pred(x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #156 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #156 (line in Coconut source)

        if (defines)(x, "__pred__"):  # type: ignore  #161 (line in Coconut source)
            return method(x, "__pred__")()  # type: ignore  #161 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #162 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  # type: ignore  #162 (line in Coconut source)
            return _coconut_case_x_7 - 1  # type: ignore  #162 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  # type: ignore  #163 (line in Coconut source)
        if _bounds(_coconut_case_x_8) is not None and fromEnum(_coconut_case_x_8) <= _bounds(_coconut_case_x_8)[0]:  # type: ignore  #163 (line in Coconut source)
            raise ValueError("pred: bad argument " + repr(_coconut_case_x_8))  #164 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #165 (line in Coconut source)
        return _to_enum_like(_coconut_case_x_9)(fromEnum(_coconut_case_x_9) - 1)  #165 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 x')  #156 (line in Coconut source)
    def pred(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #156 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_5:  # type: ignore  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #161 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  # type: ignore  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #161 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #161 (line in Coconut source)
                if (defines)(x, "__pred__"):  # type: ignore  #161 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__pred__"))()  # type: ignore  #161 (line in Coconut source)
                else:  # type: ignore  #161 (line in Coconut source)
                    _coconut_match_check_5 = False  # type: ignore  #161 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #162 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #162 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_34):  # type: ignore  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  # type: ignore  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #162 (line in Coconut source)
                        _coconut_match_check_5 = True  # type: ignore  #162 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #162 (line in Coconut source)

                return x - 1  # type: ignore  #162 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #163 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  # type: ignore  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #163 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #163 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #163 (line in Coconut source)
                if _bounds(x) is not None and fromEnum(x) <= _bounds(x)[0]:  # type: ignore  #163 (line in Coconut source)

                    raise ValueError("pred: bad argument " + repr(x))  #164 (line in Coconut source)
                else:  # type: ignore  #163 (line in Coconut source)
                    _coconut_match_check_5 = False  # type: ignore  #163 (line in Coconut source)

        if not _coconut_match_check_5:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_5 = True  #165 (line in Coconut source)
            if _coconut_match_check_5:  #165 (line in Coconut source)
                x = _coconut_match_set_name_x  #165 (line in Coconut source)

                return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) - 1)  #165 (line in Coconut source)



        if _coconut_match_check_5 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pred[A]', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




def _as_string_if_char(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #168 (line in Coconut source)
    """Enumerations of Chars are Strings."""  #169 (line in Coconut source)
    return "".join(xs) if (_coconut.isinstance)(x, str) else xs  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_string_if_char)  #168 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _int_enum_from_then_to(n: int, n2: int, m: int) -> _coconut.typing.Iterable[int]:  #173 (line in Coconut source)
    _coconut_where_step_0 = n2 - n  #178 (line in Coconut source)


    if _coconut_where_step_0 == 0:  #174 (line in Coconut source)
        if n <= m:  #174 (line in Coconut source)
            return _coconut_tail_call_of(iterate)(ident, n)  #174 (line in Coconut source)
        return ()  #174 (line in Coconut source)
    return range(n, m + 1, _coconut_where_step_0) if _coconut_where_step_0 > 0 else range(n, m - 1, _coconut_where_step_0)  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_enum_from_then_to)  #173 (line in Coconut source)


def _fractional_enum_from_then(n: T.Any, n2: T.Any) -> _coconut.typing.Iterable[T.Any]:  #181 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (n,), lambda: _fractional_enum_from_then(n2, n2 + n2 - n))))  # type: ignore  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fractional_enum_from_then)  #181 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def enumFrom(x: _coconut_typevar_A_4) -> _coconut.typing.Iterable[_coconut_typevar_A_4]:  #185 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    -- overridden by the __enumFrom__ method, as the other three are by the
    --  methods with their names; by default, they go through fromEnum
    """  #185 (line in Coconut source)

        if (defines)(x, "__enumFrom__"):  # type: ignore  #193 (line in Coconut source)
            return method(x, "__enumFrom__")()  # type: ignore  #193 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #194 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  # type: ignore  #194 (line in Coconut source)
            return _fractional_enum_from_then(_coconut_case_x_10, _coconut_case_x_10 + 1)  # type: ignore  #194 (line in Coconut source)
        # an Integer (since the fractional case came first)
        if _coconut.bool():  # type: ignore  #196 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  # type: ignore  #196 (line in Coconut source)
            return count(_coconut_case_x_11)  # type: ignore  #196 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  # type: ignore  #197 (line in Coconut source)
        if _bounds(_coconut_case_x_12) is not None:  # type: ignore  #197 (line in Coconut source)
            return enumFromTo(_coconut_case_x_12, toEnum(_bounds(_coconut_case_x_12)[1], type(_coconut_case_x_12)))  # type: ignore  #197 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #198 (line in Coconut source)
        return (map)(_to_enum_like(_coconut_case_x_13), count(fromEnum(_coconut_case_x_13)))  #198 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 x')  #185 (line in Coconut source)
    def enumFrom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    -- overridden by the __enumFrom__ method, as the other three are by the
    --  methods with their names; by default, they go through fromEnum
    """  #185 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_6:  # type: ignore  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #193 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  # type: ignore  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #193 (line in Coconut source)
                    _coconut_match_check_6 = True  # type: ignore  #193 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #193 (line in Coconut source)
                if (defines)(x, "__enumFrom__"):  # type: ignore  #193 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__enumFrom__"))()  # type: ignore  #193 (line in Coconut source)
                else:  # type: ignore  #193 (line in Coconut source)
                    _coconut_match_check_6 = False  # type: ignore  #193 (line in Coconut source)

        if not _coconut_match_check_6:  # type: ignore  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #194 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #194 (line in Coconut source)
                if (_is_fractional)(_coconut_match_temp_38):  # type: ignore  #194 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  # type: ignore  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #194 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #194 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #194 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #194 (line in Coconut source)

                return _coconut_tail_call_of(_fractional_enum_from_then)(x, x + 1)  # type: ignore  #194 (line in Coconut source)


        if not _coconut_match_check_6:  # type: ignore  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #196 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #196 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_39):  # type: ignore  #196 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  # type: ignore  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #196 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #196 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #196 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #196 (line in Coconut source)

                return count(x)  # type: ignore  #196 (line in Coconut source)

        if not _coconut_match_check_6:  # type: ignore  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #197 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #197 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  # type: ignore  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #197 (line in Coconut source)
                    _coconut_match_check_6 = True  # type: ignore  #197 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #197 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #197 (line in Coconut source)
                if _bounds(x) is not None:  # type: ignore  #197 (line in Coconut source)

                    return _coconut_tail_call_of(enumFromTo)(x, toEnum(_bounds(x)[1], type(x)))  # type: ignore  #197 (line in Coconut source)
                else:  # type: ignore  #197 (line in Coconut source)
                    _coconut_match_check_6 = False  # type: ignore  #197 (line in Coconut source)

        if not _coconut_match_check_6:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_6 = True  #198 (line in Coconut source)
            if _coconut_match_check_6:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)

                return (map)(_to_enum_like(x), count(fromEnum(x)))  #198 (line in Coconut source)



        if _coconut_match_check_6 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFrom[A]', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def enumFromThen(x: _coconut_typevar_A_5, x2: _coconut_typevar_A_5) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #201 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #201 (line in Coconut source)

        if (defines)(x, "__enumFromThen__"):  # type: ignore  #207 (line in Coconut source)
            return method(x, "__enumFromThen__")(x2)  # type: ignore  #207 (line in Coconut source)
        _coconut_case_x_14 = _coconut_sentinel  #208 (line in Coconut source)
        if _is_fractional(_coconut_case_x_14) or _is_fractional(x2):  #208 (line in Coconut source)
            return _fractional_enum_from_then(  #208 (line in Coconut source)
                _like_other(_coconut_case_x_14, x2), x2)  #209 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #211 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_x2_0 = _coconut_sentinel  # type: ignore  #211 (line in Coconut source)
            return count(_coconut_case_x_15, _coconut_case_x2_0 - _coconut_case_x_15)  # type: ignore  #211 (line in Coconut source)
        _coconut_case_x_16 = _coconut_case_x2_1 = _coconut_sentinel  # type: ignore  #212 (line in Coconut source)
        if _bounds(_coconut_case_x_16) is not None:  # type: ignore  #212 (line in Coconut source)
            return enumFromThenTo(_coconut_case_x_16, _coconut_case_x2_1, toEnum(_bounds(_coconut_case_x_16)[1] if fromEnum(_coconut_case_x2_1) >= fromEnum(_coconut_case_x_16) else _bounds(_coconut_case_x_16)[0], type(_coconut_case_x_16)))  # type: ignore  #212 (line in Coconut source)
        _coconut_case_x_17 = _coconut_case_x2_2 = _coconut_sentinel  #215 (line in Coconut source)
        return (map)(  #215 (line in Coconut source)
            _to_enum_like(_coconut_case_x_17),  #216 (line in Coconut source)
            count(fromEnum(_coconut_case_x_17), fromEnum(_coconut_case_x2_2) - fromEnum(_coconut_case_x_17)))  #215 (line in Coconut source)


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 x, x2')  #201 (line in Coconut source)
    def enumFromThen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #201 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_7:  # type: ignore  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #207 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #207 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #207 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  # type: ignore  #207 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_43  # type: ignore  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #207 (line in Coconut source)
                    _coconut_match_check_7 = True  # type: ignore  #207 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #207 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #207 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #207 (line in Coconut source)
                if (defines)(x, "__enumFromThen__"):  # type: ignore  #207 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__enumFromThen__"))(x2)  # type: ignore  #207 (line in Coconut source)
                else:  # type: ignore  #207 (line in Coconut source)
                    _coconut_match_check_7 = False  # type: ignore  #207 (line in Coconut source)

        if not _coconut_match_check_7:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #208 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #208 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #208 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_45  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_7 = True  #208 (line in Coconut source)
            if _coconut_match_check_7:  #208 (line in Coconut source)
                x = _coconut_match_set_name_x  #208 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #208 (line in Coconut source)
                if _is_fractional(x) or _is_fractional(x2):  #208 (line in Coconut source)

                    return _coconut_tail_call_of(_fractional_enum_from_then)(  #208 (line in Coconut source)
                        _like_other(x, x2), x2)  #209 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_7 = False  #208 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #211 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #211 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #211 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_46):  # type: ignore  #211 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_46  # type: ignore  #211 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_47  # type: ignore  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #211 (line in Coconut source)
                        _coconut_match_check_7 = True  # type: ignore  #211 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #211 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #211 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #211 (line in Coconut source)

                return count(x, x2 - x)  # type: ignore  #211 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #212 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #212 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #212 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_48  # type: ignore  #212 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_49  # type: ignore  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #212 (line in Coconut source)
                    _coconut_match_check_7 = True  # type: ignore  #212 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #212 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #212 (line in Coconut source)
                if _bounds(x) is not None:  # type: ignore  #212 (line in Coconut source)

                    return _coconut_tail_call_of(enumFromThenTo)(x, x2, toEnum(_bounds(x)[1] if fromEnum(x2) >= fromEnum(x) else _bounds(x)[0], type(x)))  # type: ignore  #212 (line in Coconut source)
                else:  # type: ignore  #212 (line in Coconut source)
                    _coconut_match_check_7 = False  # type: ignore  #212 (line in Coconut source)

        if not _coconut_match_check_7:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #215 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_50  #215 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_51  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_7 = True  #215 (line in Coconut source)
            if _coconut_match_check_7:  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #215 (line in Coconut source)

                return (map)(  #215 (line in Coconut source)
                    _to_enum_like(x),  #216 (line in Coconut source)
                    count(fromEnum(x), fromEnum(x2) - fromEnum  #215 (line in Coconut source)
                    (x)))  #216 (line in Coconut source)



        if _coconut_match_check_7 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThen[A]', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




@_coconut_tco  #220 (line in Coconut source)
def _like_other(x: T.Any, y: T.Any) -> T.Any:  #220 (line in Coconut source)
    """x as the type of y, if x is an int (in Haskell, they have the same type)."""  #221 (line in Coconut source)
    if (_coconut.isinstance)(x, int):  #222 (line in Coconut source)
        return _coconut_tail_call_of(type(y))(x)  #222 (line in Coconut source)
    return x  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like_other)  #220 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def enumFromTo(x: _coconut_typevar_A_6, y: _coconut_typevar_A_6) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #225 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #225 (line in Coconut source)

        if (defines)(x, "__enumFromTo__"):  # type: ignore  #232 (line in Coconut source)
            return method(x, "__enumFromTo__")(y)  # type: ignore  #232 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #233 (line in Coconut source)
        if _is_fractional(_coconut_case_x_18) or _is_fractional(y):  #233 (line in Coconut source)
            start = (_like_other)(_coconut_case_x_18, y)  #234 (line in Coconut source)
            return (takewhile)(_coconut_complex_partial(_coconut.operator.le, {1: y + _Fraction(1, 2)}, 2, ()), _fractional_enum_from_then(start, start + 1))  # type: ignore  #235 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #236 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_y_0 = _coconut_sentinel  # type: ignore  #236 (line in Coconut source)
            return range(_coconut_case_x_19, _coconut_case_y_0 + 1)  # type: ignore  #236 (line in Coconut source)
        _coconut_case_x_20 = _coconut_case_y_1 = _coconut_sentinel  #237 (line in Coconut source)
        return (  #237 (line in Coconut source)
            (_as_string_if_char)(  #240 (line in Coconut source)
            _coconut_case_x_20, (map)(_to_enum_like(_coconut_case_x_20),  #239 (line in Coconut source)
            range(fromEnum(_coconut_case_x_20), fromEnum(_coconut_case_y_1) + 1))))  #238 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #225 (line in Coconut source)
    def enumFromTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #225 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
        if not _coconut_match_check_8:  # type: ignore  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #232 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #232 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #232 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_52  # type: ignore  #232 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_53  # type: ignore  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #232 (line in Coconut source)
                    _coconut_match_check_8 = True  # type: ignore  #232 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #232 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #232 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #232 (line in Coconut source)
                if (defines)(x, "__enumFromTo__"):  # type: ignore  #232 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__enumFromTo__"))(y)  # type: ignore  #232 (line in Coconut source)
                else:  # type: ignore  #232 (line in Coconut source)
                    _coconut_match_check_8 = False  # type: ignore  #232 (line in Coconut source)

        if not _coconut_match_check_8:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #233 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #233 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_54  #233 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_55  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_8 = True  #233 (line in Coconut source)
            if _coconut_match_check_8:  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)
                y = _coconut_match_set_name_y  #233 (line in Coconut source)
                if _is_fractional(x) or _is_fractional(y):  #233 (line in Coconut source)

                    start = (_like_other)(x, y)  #234 (line in Coconut source)
                    return (takewhile)(_coconut_complex_partial(_coconut.operator.le, {1: y + _Fraction(1, 2)}, 2, ()), _fractional_enum_from_then(start, start + 1))  # type: ignore  #235 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut_match_check_8 = False  #233 (line in Coconut source)

        if not _coconut_match_check_8:  # type: ignore  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #236 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #236 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #236 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_56):  # type: ignore  #236 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56  # type: ignore  #236 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_57  # type: ignore  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #236 (line in Coconut source)
                        _coconut_match_check_8 = True  # type: ignore  #236 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #236 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #236 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #236 (line in Coconut source)

                return range(x, y + 1)  # type: ignore  #236 (line in Coconut source)

        if not _coconut_match_check_8:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #237 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #237 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #237 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_59  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_8 = True  #237 (line in Coconut source)
            if _coconut_match_check_8:  #237 (line in Coconut source)
                x = _coconut_match_set_name_x  #237 (line in Coconut source)
                y = _coconut_match_set_name_y  #237 (line in Coconut source)

                return _coconut_tail_call_of((_as_string_if_char))(x,  #240 (line in Coconut source)
                    (map)(_to_enum_like(x),  #239 (line in Coconut source)
                    range(fromEnum(x), fromEnum(y) + 1)))  #238 (line in Coconut source)



        if _coconut_match_check_8 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromTo[A]', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




if TYPE_CHECKING:  #244 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def enumFromThenTo(x: _coconut_typevar_A_7, x2: _coconut_typevar_A_7, y: _coconut_typevar_A_7) -> _coconut.typing.Iterable[_coconut_typevar_A_7]:  #244 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #244 (line in Coconut source)

        if (defines)(x, "__enumFromThenTo__"):  # type: ignore  #251 (line in Coconut source)
            return method(x, "__enumFromThenTo__")(x2, y)  # type: ignore  #251 (line in Coconut source)
        _coconut_case_x_21 = _coconut_sentinel  #254 (line in Coconut source)
        if _is_fractional(_coconut_case_x_21) or _is_fractional(x2) or _is_fractional(y):  #254 (line in Coconut source)
            mid = (x2 - _coconut_case_x_21) / 2  # type: ignore  #255 (line in Coconut source)
            cond = (_coconut_complex_partial(_coconut.operator.le, {1: y + mid}, 2, ())) if x2 >= _coconut_case_x_21 else (_coconut_complex_partial(_coconut.operator.ge, {1: y + mid}, 2, ()))  # type: ignore  #256 (line in Coconut source)
            start = (_like_other)((_like_other)(_coconut_case_x_21, x2), y)  #257 (line in Coconut source)
            return (takewhile)(cond, _fractional_enum_from_then(start, (_like_other)(x2, start)))  #258 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #259 (line in Coconut source)
            _coconut_case_x_22 = _coconut_case_x2_3 = _coconut_case_y_2 = _coconut_sentinel  # type: ignore  #259 (line in Coconut source)
            return _int_enum_from_then_to(_coconut_case_x_22, _coconut_case_x2_3, _coconut_case_y_2)  # type: ignore  #259 (line in Coconut source)
        _coconut_case_x_23 = _coconut_case_x2_4 = _coconut_case_y_3 = _coconut_sentinel  #260 (line in Coconut source)
        return (  #260 (line in Coconut source)
            (_as_string_if_char)(  #263 (line in Coconut source)
            _coconut_case_x_23, (map)(_to_enum_like(_coconut_case_x_23),  #262 (line in Coconut source)
            _int_enum_from_then_to(fromEnum(_coconut_case_x_23), fromEnum(_coconut_case_x2_4), fromEnum(_coconut_case_y_3)))))  #261 (line in Coconut source)


else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('0 x, x2, y')  #244 (line in Coconut source)
    def enumFromThenTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #244 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #244 (line in Coconut source)
        if not _coconut_match_check_9:  # type: ignore  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  # type: ignore  #251 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #251 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #251 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  # type: ignore  #251 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_60  # type: ignore  #251 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_61  # type: ignore  #251 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_62  # type: ignore  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #251 (line in Coconut source)
                    _coconut_match_check_9 = True  # type: ignore  #251 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #251 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #251 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #251 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #251 (line in Coconut source)
                if (defines)(x, "__enumFromThenTo__"):  # type: ignore  #251 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__enumFromThenTo__"))(x2, y)  # type: ignore  #251 (line in Coconut source)
                else:  # type: ignore  #251 (line in Coconut source)
                    _coconut_match_check_9 = False  # type: ignore  #251 (line in Coconut source)

        if not _coconut_match_check_9:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #254 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #254 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #254 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #254 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_64  #254 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_65  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_9 = True  #254 (line in Coconut source)
            if _coconut_match_check_9:  #254 (line in Coconut source)
                x = _coconut_match_set_name_x  #254 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #254 (line in Coconut source)
                y = _coconut_match_set_name_y  #254 (line in Coconut source)
                if _is_fractional(x) or _is_fractional(x2) or _is_fractional(y):  #254 (line in Coconut source)

                    mid = (x2 - x) / 2  # type: ignore  #255 (line in Coconut source)
                    cond = (_coconut_complex_partial(_coconut.operator.le, {1: y + mid}, 2, ())) if x2 >= x else (_coconut_complex_partial(_coconut.operator.ge, {1: y + mid}, 2, ()))  # type: ignore  #256 (line in Coconut source)
                    start = (_like_other)((_like_other)(x, x2), y)  #257 (line in Coconut source)
                    return (takewhile)(cond, _fractional_enum_from_then(start, (_like_other)(x2, start)))  #258 (line in Coconut source)
                else:  #254 (line in Coconut source)
                    _coconut_match_check_9 = False  #254 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  # type: ignore  #259 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #259 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #259 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  # type: ignore  #259 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_66):  # type: ignore  #259 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_66  # type: ignore  #259 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_67  # type: ignore  #259 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_68  # type: ignore  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #259 (line in Coconut source)
                        _coconut_match_check_9 = True  # type: ignore  #259 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #259 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #259 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #259 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #259 (line in Coconut source)

                return _coconut_tail_call_of(_int_enum_from_then_to)(x, x2, y)  # type: ignore  #259 (line in Coconut source)

        if not _coconut_match_check_9:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #260 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #260 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #260 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_69  #260 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_70  #260 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_71  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_9 = True  #260 (line in Coconut source)
            if _coconut_match_check_9:  #260 (line in Coconut source)
                x = _coconut_match_set_name_x  #260 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #260 (line in Coconut source)
                y = _coconut_match_set_name_y  #260 (line in Coconut source)

                return _coconut_tail_call_of((_as_string_if_char))(x,  #263 (line in Coconut source)
                    (map)(_to_enum_like(x),  #262 (line in Coconut source)
                    _int_enum_from_then_to(fromEnum(x), fromEnum(x2), fromEnum(y))))  #261 (line in Coconut source)



        if _coconut_match_check_9 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThenTo[A]', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




__all__ = [  #267 (line in Coconut source)
    "Enum",  #268 (line in Coconut source)
    "Bounded",  #269 (line in Coconut source)
    "INT_MIN_BOUND",  #270 (line in Coconut source)
    "INT_MAX_BOUND",  #271 (line in Coconut source)
    "minBound",  #272 (line in Coconut source)
    "maxBound",  #273 (line in Coconut source)
    "fromEnum",  #274 (line in Coconut source)
    "toEnum",  #275 (line in Coconut source)
    "succ",  #276 (line in Coconut source)
    "pred",  #277 (line in Coconut source)
    "enumFrom",  #278 (line in Coconut source)
    "enumFromThen",  #279 (line in Coconut source)
    "enumFromTo",  #280 (line in Coconut source)
    "enumFromThenTo"]  #281 (line in Coconut source)
