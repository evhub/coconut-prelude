#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6b13ae76

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Data/These/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.These: an inclusive or, which holds a value of one type, of the
other, or of both (the these package):

    This(1), That("a"), These(1, "a")

The union is These_, since a union's variants are bound beside it and one
of them is These. It's a Functor, Foldable, and Traversable over the "there"
(second) value; a Bifunctor, Bifoldable, and Bitraversable over both; a
Semigroup when both of its types are; and a Monad (with pure = That) when
its first type is a Semigroup, which collects the "here" values as it goes:

    These(["warning"], 1) >>= (x => These(["another"], x + 1))
        == These(["warning", "another"], 2)

Data.These.Combinators has the predicates and projections, and
Data.Semialign aligns two structures into one of Theses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import Monadic  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import mappend  #22 (line in Coconut source)
from prelude.base.classes import liftA2  #22 (line in Coconut source)
from prelude.base.classes import alt  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.util import deriving  #24 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import nonEmpty  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #50 (line in Coconut source)
class _coconut_union_These_(_coconut.union_base, Monadic[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #29 (line in Coconut source)
    """
    data These a b = This a | That b | These a b
        deriving (Eq, Ord, Show, Read)
    -- the type is These_ (a union's variants are bound beside it, and
    --  one of them is These); the "here" value is .x, the "there" one .y
    """  #35 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_These_[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_These_[_coconut.typing.Any, _coconut.typing.Any]]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('This', 'That', 'These')  #29 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    def __pure__(y: T.Any) -> These_[T.Any, T.Any]:  #42 (line in Coconut source)
        return That(y)  #42 (line in Coconut source)


    if TYPE_CHECKING:  #44 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> These_[_coconut_typevar_A_0, _coconut_typevar_C_0]:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #44 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
            if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(self)  #44 (line in Coconut source)

    else:  #44 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #44 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #44 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #44 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #44 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
            if not _coconut_match_check_0:  #46 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], This)):  #46 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #46 (line in Coconut source)
                    if TYPE_CHECKING:  #46 (line in Coconut source)
                        x = _coconut_sentinel  #46 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #46 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, This):  #46 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, This, 'This', 1)  #46 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #46 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #46 (line in Coconut source)
                                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                    _coconut_match_check_0 = True  #46 (line in Coconut source)
                    if _coconut_match_check_0:  #46 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #46 (line in Coconut source)
                            x = _coconut_match_set_name_x  #46 (line in Coconut source)

                if _coconut_match_check_0:  #46 (line in Coconut source)

                        return This(x)  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #47 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], That)):  #47 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #47 (line in Coconut source)
                    if TYPE_CHECKING:  #47 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                        y = _coconut_sentinel  #47 (line in Coconut source)
                        func = _coconut_sentinel  #47 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #47 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, That):  #47 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, That, 'That', 1)  #47 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_3  #47 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #47 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_4[0]  #47 (line in Coconut source)
                                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                    _coconut_match_check_0 = True  #47 (line in Coconut source)
                    if _coconut_match_check_0:  #47 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #47 (line in Coconut source)
                            y = _coconut_match_set_name_y  #47 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #47 (line in Coconut source)
                            func = _coconut_match_set_name_func  #47 (line in Coconut source)

                if _coconut_match_check_0:  #47 (line in Coconut source)

                        return That(func(y))  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], These)):  #48 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #48 (line in Coconut source)
                    if TYPE_CHECKING:  #48 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                        x = _coconut_sentinel  #48 (line in Coconut source)
                        y = _coconut_sentinel  #48 (line in Coconut source)
                        func = _coconut_sentinel  #48 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #48 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #48 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, These):  #48 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, These, 'These', 2)  #48 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_6  #48 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #48 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_7[0]  #48 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_7[1]  #48 (line in Coconut source)
                                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                    _coconut_match_check_0 = True  #48 (line in Coconut source)
                    if _coconut_match_check_0:  #48 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #48 (line in Coconut source)
                            x = _coconut_match_set_name_x  #48 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #48 (line in Coconut source)
                            y = _coconut_match_set_name_y  #48 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #48 (line in Coconut source)
                            func = _coconut_match_set_name_func  #48 (line in Coconut source)

                if _coconut_match_check_0:  #48 (line in Coconut source)

                        return These(x, func(y))  #48 (line in Coconut source)


            if _coconut_match_check_0 is False:  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[C]:', _coconut_match_args)  #44 (line in Coconut source)




    if TYPE_CHECKING:  #50 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_1], g: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_D_0]) -> These_[_coconut_typevar_C_1, _coconut_typevar_D_0]:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #50 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_1], g: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_D_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #50 (line in Coconut source)
                pass  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                _coconut.match_must_be_total(self)  #50 (line in Coconut source)

    else:  #50 (line in Coconut source)
        @_coconut_match_params('1 self, f, g')  #50 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #50 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #50 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
            if not _coconut_match_check_1:  #52 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 3)) and (_coconut.isinstance(_coconut_match_args[0], This)):  #52 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #52 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #52 (line in Coconut source)
                    if TYPE_CHECKING:  #52 (line in Coconut source)
                        x = _coconut_sentinel  #52 (line in Coconut source)
                        f = _coconut_sentinel  #52 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_args[1]  #52 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, This):  #52 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, This, 'This', 1)  #52 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #52 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #52 (line in Coconut source)
                                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                    _coconut_match_check_1 = True  #52 (line in Coconut source)
                    if _coconut_match_check_1:  #52 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #52 (line in Coconut source)
                            x = _coconut_match_set_name_x  #52 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #52 (line in Coconut source)
                            f = _coconut_match_set_name_f  #52 (line in Coconut source)

                if _coconut_match_check_1:  #52 (line in Coconut source)

                        return This(f(x))  #52 (line in Coconut source)

            if not _coconut_match_check_1:  #53 (line in Coconut source)
                if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 3)) and (_coconut.isinstance(_coconut_match_args[0], That)):  #53 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #53 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #53 (line in Coconut source)
                    if TYPE_CHECKING:  #53 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                        y = _coconut_sentinel  #53 (line in Coconut source)
                        g = _coconut_sentinel  #53 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #53 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #53 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, That):  #53 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, That, 'That', 1)  #53 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_11  #53 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #53 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_12[0]  #53 (line in Coconut source)
                                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                    _coconut_match_check_1 = True  #53 (line in Coconut source)
                    if _coconut_match_check_1:  #53 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #53 (line in Coconut source)
                            y = _coconut_match_set_name_y  #53 (line in Coconut source)
                        if _coconut_match_set_name_g is not _coconut_sentinel:  #53 (line in Coconut source)
                            g = _coconut_match_set_name_g  #53 (line in Coconut source)

                if _coconut_match_check_1:  #53 (line in Coconut source)

                        return That(g(y))  #53 (line in Coconut source)

            if not _coconut_match_check_1:  #54 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 3)) and (_coconut.isinstance(_coconut_match_args[0], These)):  #54 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #54 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #54 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #54 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #54 (line in Coconut source)
                    if TYPE_CHECKING:  #54 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                        x = _coconut_sentinel  #54 (line in Coconut source)
                        y = _coconut_sentinel  #54 (line in Coconut source)
                        f = _coconut_sentinel  #54 (line in Coconut source)
                        g = _coconut_sentinel  #54 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #54 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #54 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #54 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, These):  #54 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_13, These, 'These', 2)  #54 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_14  #54 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_15  #54 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #54 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_16[0]  #54 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_16[1]  #54 (line in Coconut source)
                                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                    _coconut_match_check_1 = True  #54 (line in Coconut source)
                    if _coconut_match_check_1:  #54 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #54 (line in Coconut source)
                            x = _coconut_match_set_name_x  #54 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #54 (line in Coconut source)
                            y = _coconut_match_set_name_y  #54 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #54 (line in Coconut source)
                            f = _coconut_match_set_name_f  #54 (line in Coconut source)
                        if _coconut_match_set_name_g is not _coconut_sentinel:  #54 (line in Coconut source)
                            g = _coconut_match_set_name_g  #54 (line in Coconut source)

                if _coconut_match_check_1:  #54 (line in Coconut source)

                        return These(f(x), g(y))  #54 (line in Coconut source)


            if _coconut_match_check_1 is False:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__[C, D]:', _coconut_match_args)  #50 (line in Coconut source)




    if TYPE_CHECKING:  #56 (line in Coconut source)
        @_coconut_tco  #56 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #56 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #56 (line in Coconut source)
                pass  #56 (line in Coconut source)
            else:  #56 (line in Coconut source)
                _coconut.match_must_be_total(self)  #56 (line in Coconut source)

    else:  #56 (line in Coconut source)
        @_coconut_tco  #56 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #57 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #56 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #56 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #56 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #56 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
            if not _coconut_match_check_2:  #58 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], This)):  #58 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #58 (line in Coconut source)
                    if TYPE_CHECKING:  #58 (line in Coconut source)
                        x = _coconut_sentinel  #58 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0]  #58 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, This):  #58 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, This, 'This', 1)  #58 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #58 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_18[0]  #58 (line in Coconut source)
                                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                    _coconut_match_check_2 = True  #58 (line in Coconut source)
                    if _coconut_match_check_2:  #58 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #58 (line in Coconut source)
                            x = _coconut_match_set_name_x  #58 (line in Coconut source)

                if _coconut_match_check_2:  #58 (line in Coconut source)

                        return This(x)  #58 (line in Coconut source)

            if not _coconut_match_check_2:  #59 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], That)):  #59 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #59 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #59 (line in Coconut source)
                    if TYPE_CHECKING:  #59 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                        y = _coconut_sentinel  #59 (line in Coconut source)
                        func = _coconut_sentinel  #59 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[0]  #59 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #59 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, That):  #59 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, That, 'That', 1)  #59 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_20  #59 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #59 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_21[0]  #59 (line in Coconut source)
                                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                    _coconut_match_check_2 = True  #59 (line in Coconut source)
                    if _coconut_match_check_2:  #59 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #59 (line in Coconut source)
                            y = _coconut_match_set_name_y  #59 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #59 (line in Coconut source)
                            func = _coconut_match_set_name_func  #59 (line in Coconut source)
# This(x) <> r mappends the heres and keeps r's there
                if _coconut_match_check_2:  #59 (line in Coconut source)

                        return _coconut_tail_call_of(func)(y)  #59 (line in Coconut source)


            if not _coconut_match_check_2:  #61 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], These)):  #61 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #61 (line in Coconut source)
                    if TYPE_CHECKING:  #61 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                        x = _coconut_sentinel  #61 (line in Coconut source)
                        y = _coconut_sentinel  #61 (line in Coconut source)
                        func = _coconut_sentinel  #61 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0]  #61 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #61 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, These):  #61 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, These, 'These', 2)  #61 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_23  #61 (line in Coconut source)
                            if _coconut_match_temp_24 is not None:  #61 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #61 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_24[1]  #61 (line in Coconut source)
                                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                    _coconut_match_check_2 = True  #61 (line in Coconut source)
                    if _coconut_match_check_2:  #61 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #61 (line in Coconut source)
                            x = _coconut_match_set_name_x  #61 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #61 (line in Coconut source)
                            y = _coconut_match_set_name_y  #61 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #61 (line in Coconut source)
                            func = _coconut_match_set_name_func  #61 (line in Coconut source)

                if _coconut_match_check_2:  #61 (line in Coconut source)

                        return _coconut_tail_call_of(mappend)(This(x), func(y))  #61 (line in Coconut source)


            if _coconut_match_check_2 is False:  #56 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__:', _coconut_match_args)  #56 (line in Coconut source)




    @_coconut_tco  #63 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
# the heres and the theres combine separately, as Maybes
        return _coconut_tail_call_of(_from_parts)(mappend(justHere(self), justHere(other)), mappend(justThere(self), justThere(other)))  #65 (line in Coconut source)


    if TYPE_CHECKING:  #67 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> T.Tuple[_coconut_typevar_B_0, ...]:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_3(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
            if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(self)  #67 (line in Coconut source)

    else:  #67 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Tuple[_coconut_typevar_B_0, ...]'}, classdict=_coconut.locals())  #67 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #67 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #67 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #67 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
            if not _coconut_match_check_3:  #69 (line in Coconut source)
                if not TYPE_CHECKING:  #69 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #69 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], This)):  #69 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[0]  #69 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_25, This):  #69 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, This, 'This', 1)  #69 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #69 (line in Coconut source)
                                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                    _coconut_match_check_3 = True  #69 (line in Coconut source)

                if _coconut_match_check_3:  #69 (line in Coconut source)

                        return ()  #69 (line in Coconut source)

            if not _coconut_match_check_3:  #70 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], That)):  #70 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #70 (line in Coconut source)
                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                        y = _coconut_sentinel  #70 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #70 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_27, That):  #70 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, That, 'That', 1)  #70 (line in Coconut source)
                            if _coconut_match_temp_28 is not None:  #70 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_28[0]  #70 (line in Coconut source)
                                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                    _coconut_match_check_3 = True  #70 (line in Coconut source)
                    if _coconut_match_check_3:  #70 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #70 (line in Coconut source)
                            y = _coconut_match_set_name_y  #70 (line in Coconut source)

                if _coconut_match_check_3:  #70 (line in Coconut source)

                        return (y,)  #70 (line in Coconut source)

            if not _coconut_match_check_3:  #71 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], These)):  #71 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #71 (line in Coconut source)
                    if TYPE_CHECKING:  #71 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                        y = _coconut_sentinel  #71 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[0]  #71 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, These):  #71 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, These, 'These', 2)  #71 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #71 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_30[1]  #71 (line in Coconut source)
                                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                    _coconut_match_check_3 = True  #71 (line in Coconut source)
                    if _coconut_match_check_3:  #71 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #71 (line in Coconut source)
                            y = _coconut_match_set_name_y  #71 (line in Coconut source)

                if _coconut_match_check_3:  #71 (line in Coconut source)

                        return (y,)  #71 (line in Coconut source)


            if _coconut_match_check_3 is False:  #67 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args)  #67 (line in Coconut source)




    if TYPE_CHECKING:  #73 (line in Coconut source)
        @_coconut_tco  #73 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #73 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_4(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
            if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(self)  #73 (line in Coconut source)

    else:  #73 (line in Coconut source)
        @_coconut_tco  #73 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #74 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #73 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #73 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #73 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #73 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
            if not _coconut_match_check_4:  #75 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], This)):  #75 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #75 (line in Coconut source)
                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        t = _coconut_sentinel  #75 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("t" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_args[0]  #75 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_args[0]  #75 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_31, This):  #75 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, This, 'This', 1)  #75 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #75 (line in Coconut source)
                                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                    _coconut_match_check_4 = True  #75 (line in Coconut source)
                    if _coconut_match_check_4:  #75 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #75 (line in Coconut source)
                            t = _coconut_match_set_name_t  #75 (line in Coconut source)

                if _coconut_match_check_4:  #75 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(t)  #75 (line in Coconut source)

            if not _coconut_match_check_4:  #76 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], That)):  #76 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #76 (line in Coconut source)
                    if TYPE_CHECKING:  #76 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                        y = _coconut_sentinel  #76 (line in Coconut source)
                        func = _coconut_sentinel  #76 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_args[0]  #76 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #76 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, That):  #76 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, That, 'That', 1)  #76 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_34  #76 (line in Coconut source)
                            if _coconut_match_temp_35 is not None:  #76 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_35[0]  #76 (line in Coconut source)
                                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                    _coconut_match_check_4 = True  #76 (line in Coconut source)
                    if _coconut_match_check_4:  #76 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #76 (line in Coconut source)
                            y = _coconut_match_set_name_y  #76 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #76 (line in Coconut source)
                            func = _coconut_match_set_name_func  #76 (line in Coconut source)

                if _coconut_match_check_4:  #76 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(That, func(y))  #76 (line in Coconut source)

            if not _coconut_match_check_4:  #77 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], These)):  #77 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #77 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #77 (line in Coconut source)
                    if TYPE_CHECKING:  #77 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                        x = _coconut_sentinel  #77 (line in Coconut source)
                        y = _coconut_sentinel  #77 (line in Coconut source)
                        func = _coconut_sentinel  #77 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[0]  #77 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #77 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_36, These):  #77 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, These, 'These', 2)  #77 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_37  #77 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #77 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_38[0]  #77 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_38[1]  #77 (line in Coconut source)
                                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                    _coconut_match_check_4 = True  #77 (line in Coconut source)
                    if _coconut_match_check_4:  #77 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #77 (line in Coconut source)
                            x = _coconut_match_set_name_x  #77 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #77 (line in Coconut source)
                            y = _coconut_match_set_name_y  #77 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #77 (line in Coconut source)
                            func = _coconut_match_set_name_func  #77 (line in Coconut source)

                if _coconut_match_check_4:  #77 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(_coconut_partial(These, x), func(y))  #77 (line in Coconut source)


            if _coconut_match_check_4 is False:  #73 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #73 (line in Coconut source)




    if TYPE_CHECKING:  #79 (line in Coconut source)
        def __bitoList__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> T.Tuple[T.Any, ...]:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #79 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_5(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
            if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #79 (line in Coconut source)
                pass  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(self)  #79 (line in Coconut source)

    else:  #79 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Tuple[T.Any, ...]'}, classdict=_coconut.locals())  #79 (line in Coconut source)
        def __bitoList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #79 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #79 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
            if not _coconut_match_check_5:  #81 (line in Coconut source)
                if not TYPE_CHECKING:  #81 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut_match_args_len == 1)  #81 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], This)):  #81 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #81 (line in Coconut source)
                    if TYPE_CHECKING:  #81 (line in Coconut source)
                        x = _coconut_sentinel  #81 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[0]  #81 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_39, This):  #81 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, This, 'This', 1)  #81 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #81 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_40[0]  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_5 = True  #81 (line in Coconut source)
                    if _coconut_match_check_5:  #81 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #81 (line in Coconut source)
                            x = _coconut_match_set_name_x  #81 (line in Coconut source)

                if _coconut_match_check_5:  #81 (line in Coconut source)

                        return (Left(x),)  #81 (line in Coconut source)

            if not _coconut_match_check_5:  #82 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], That)):  #82 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #82 (line in Coconut source)
                    if TYPE_CHECKING:  #82 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                        y = _coconut_sentinel  #82 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[0]  #82 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_41, That):  #82 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, That, 'That', 1)  #82 (line in Coconut source)
                            if _coconut_match_temp_42 is not None:  #82 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_42[0]  #82 (line in Coconut source)
                                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                    _coconut_match_check_5 = True  #82 (line in Coconut source)
                    if _coconut_match_check_5:  #82 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #82 (line in Coconut source)
                            y = _coconut_match_set_name_y  #82 (line in Coconut source)

                if _coconut_match_check_5:  #82 (line in Coconut source)

                        return (Right(y),)  #82 (line in Coconut source)

            if not _coconut_match_check_5:  #83 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], These)):  #83 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #83 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #83 (line in Coconut source)
                    if TYPE_CHECKING:  #83 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                        x = _coconut_sentinel  #83 (line in Coconut source)
                        y = _coconut_sentinel  #83 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[0]  #83 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_43, These):  #83 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, These, 'These', 2)  #83 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #83 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_44[0]  #83 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_44[1]  #83 (line in Coconut source)
                                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                    _coconut_match_check_5 = True  #83 (line in Coconut source)
                    if _coconut_match_check_5:  #83 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #83 (line in Coconut source)
                            x = _coconut_match_set_name_x  #83 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #83 (line in Coconut source)
                            y = _coconut_match_set_name_y  #83 (line in Coconut source)

                if _coconut_match_check_5:  #83 (line in Coconut source)

                        return (Left(x), Right(y))  #83 (line in Coconut source)


            if _coconut_match_check_5 is False:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitoList__:', _coconut_match_args)  #79 (line in Coconut source)




    if TYPE_CHECKING:  #85 (line in Coconut source)
        @_coconut_tco  #85 (line in Coconut source)
        def __bitraverse__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], g: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_6(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], g: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
            if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #85 (line in Coconut source)
                pass  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                _coconut.match_must_be_total(self)  #85 (line in Coconut source)

    else:  #85 (line in Coconut source)
        @_coconut_tco  #85 (line in Coconut source)
        @_coconut_match_params('1 self, f, g', {"f": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "g": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #86 (line in Coconut source)
        def __bitraverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #85 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #85 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #85 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
            if not _coconut_match_check_6:  #87 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 3)) and (_coconut.isinstance(_coconut_match_args[0], This)):  #87 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #87 (line in Coconut source)
                    if TYPE_CHECKING:  #87 (line in Coconut source)
                        x = _coconut_sentinel  #87 (line in Coconut source)
                        f = _coconut_sentinel  #87 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_args[1]  #87 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_45, This):  #87 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, This, 'This', 1)  #87 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #87 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_46[0]  #87 (line in Coconut source)
                                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                    _coconut_match_check_6 = True  #87 (line in Coconut source)
                    if _coconut_match_check_6:  #87 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #87 (line in Coconut source)
                            x = _coconut_match_set_name_x  #87 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #87 (line in Coconut source)
                            f = _coconut_match_set_name_f  #87 (line in Coconut source)

                if _coconut_match_check_6:  #87 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(This, f(x))  #87 (line in Coconut source)

            if not _coconut_match_check_6:  #88 (line in Coconut source)
                if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 3)) and (_coconut.isinstance(_coconut_match_args[0], That)):  #88 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #88 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #88 (line in Coconut source)
                    if TYPE_CHECKING:  #88 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                        y = _coconut_sentinel  #88 (line in Coconut source)
                        g = _coconut_sentinel  #88 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[0]  #88 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #88 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_47, That):  #88 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, That, 'That', 1)  #88 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_48  #88 (line in Coconut source)
                            if _coconut_match_temp_49 is not None:  #88 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_49[0]  #88 (line in Coconut source)
                                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                    _coconut_match_check_6 = True  #88 (line in Coconut source)
                    if _coconut_match_check_6:  #88 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #88 (line in Coconut source)
                            y = _coconut_match_set_name_y  #88 (line in Coconut source)
                        if _coconut_match_set_name_g is not _coconut_sentinel:  #88 (line in Coconut source)
                            g = _coconut_match_set_name_g  #88 (line in Coconut source)

                if _coconut_match_check_6:  #88 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(That, g(y))  #88 (line in Coconut source)

            if not _coconut_match_check_6:  #89 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 3)) and (_coconut.isinstance(_coconut_match_args[0], These)):  #89 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #89 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #89 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #89 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #89 (line in Coconut source)
                    if TYPE_CHECKING:  #89 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                        x = _coconut_sentinel  #89 (line in Coconut source)
                        y = _coconut_sentinel  #89 (line in Coconut source)
                        f = _coconut_sentinel  #89 (line in Coconut source)
                        g = _coconut_sentinel  #89 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[0]  #89 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #89 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #89 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_50, These):  #89 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_50, These, 'These', 2)  #89 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_51  #89 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_52  #89 (line in Coconut source)
                            if _coconut_match_temp_53 is not None:  #89 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_53[0]  #89 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_53[1]  #89 (line in Coconut source)
                                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                    _coconut_match_check_6 = True  #89 (line in Coconut source)
                    if _coconut_match_check_6:  #89 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #89 (line in Coconut source)
                            x = _coconut_match_set_name_x  #89 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #89 (line in Coconut source)
                            y = _coconut_match_set_name_y  #89 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #89 (line in Coconut source)
                            f = _coconut_match_set_name_f  #89 (line in Coconut source)
                        if _coconut_match_set_name_g is not _coconut_sentinel:  #89 (line in Coconut source)
                            g = _coconut_match_set_name_g  #89 (line in Coconut source)

                if _coconut_match_check_6:  #89 (line in Coconut source)

                        return _coconut_tail_call_of(liftA2)(These, f(x), g(y))  #89 (line in Coconut source)



            if _coconut_match_check_6 is False:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitraverse__:', _coconut_match_args)  #85 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
_coconut.class_named(_coconut_py_str('These_'))(_coconut_union_These_)  #29 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_This(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #36 (line in Coconut source)
        __match_args__ = ('x',)  #36 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0') -> 'This[_coconut_typevar_A_0, _coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_This(_coconut.typing.NamedTuple("This", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class This(_coconut_union_These_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_This[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant, Monadic[_coconut_typevar_B_0]):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('x',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        x: _coconut_typevar_A_0  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_That(_coconut.typing.Tuple['_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #37 (line in Coconut source)
        __match_args__ = ('y',)  #37 (line in Coconut source)
        def __new__(cls, y: '_coconut_typevar_B_0') -> 'That[_coconut.typing.Any, _coconut_typevar_B_0]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def y(self) -> '_coconut_typevar_B_0':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_That(_coconut.typing.NamedTuple("That", [("y", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class That(_coconut_union_These_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_That[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant, Monadic[_coconut_typevar_B_0]):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('y',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        y: _coconut_typevar_B_0  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('y',))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_These(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
        __match_args__ = ('x', 'y')  #38 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_B_0'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def y(self) -> '_coconut_typevar_B_0':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_These(_coconut.typing.NamedTuple("These", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class These(_coconut_union_These_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_These[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant, Monadic[_coconut_typevar_B_0]):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('x', 'y')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        x: _coconut_typevar_A_0  #38 (line in Coconut source)
        y: _coconut_typevar_B_0  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #38 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    These_ = _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_These_.__union_variants__ = (This, That, These)  #29 (line in Coconut source)
    _coconut_union_These_.__union__ = _coconut_union_These_  #29 (line in Coconut source)
    These_ = _coconut_union_These_  #29 (line in Coconut source)

deriving("Ord", "Read")(These_)  #92 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def justHere(t: These_[_coconut_typevar_A_1, T.Any]) -> Maybe[_coconut_typevar_A_1]:  #95 (line in Coconut source)
        """
    justHere :: These a b -> Maybe a
    -- the here value of a This or a These (from Data.These.Combinators)
    """  #95 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #95 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_7(t: These_[_coconut_typevar_A_1, T.Any]) -> None:  #95 (line in Coconut source)
        if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #95 (line in Coconut source)
            pass  #95 (line in Coconut source)
        else:  #95 (line in Coconut source)
            _coconut.match_must_be_total(t)  #95 (line in Coconut source)

else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('1 t')  #99 (line in Coconut source)
    def justHere(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """
    justHere :: These a b -> Maybe a
    -- the here value of a This or a These (from Data.These.Combinators)
    """  #95 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #95 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #95 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #95 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #95 (line in Coconut source)
        if not _coconut_match_check_7:  #101 (line in Coconut source)
            if not TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_match_args_len == 1)  #101 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], This)):  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    x = _coconut_sentinel  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, This):  #101 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, This, 'This', 1)  #101 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #101 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_55[0]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_7 = True  #101 (line in Coconut source)
                if _coconut_match_check_7:  #101 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #101 (line in Coconut source)
                        x = _coconut_match_set_name_x  #101 (line in Coconut source)

            if _coconut_match_check_7:  #101 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #101 (line in Coconut source)

        if not _coconut_match_check_7:  #102 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], That)):  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, That):  #102 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, That, 'That', 1)  #102 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_7 = True  #102 (line in Coconut source)

            if _coconut_match_check_7:  #102 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #102 (line in Coconut source)

        if not _coconut_match_check_7:  #103 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], These)):  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                    x = _coconut_sentinel  #103 (line in Coconut source)
                if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #103 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, These):  #103 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, These, 'These', 2)  #103 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #103 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_59[0]  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_7 = True  #103 (line in Coconut source)
                if _coconut_match_check_7:  #103 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #103 (line in Coconut source)
                        x = _coconut_match_set_name_x  #103 (line in Coconut source)

            if _coconut_match_check_7:  #103 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #103 (line in Coconut source)



        if _coconut_match_check_7 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justHere[A]:', _coconut_match_args)  #95 (line in Coconut source)




if TYPE_CHECKING:  #106 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def justThere(t: These_[T.Any, _coconut_typevar_B_1]) -> Maybe[_coconut_typevar_B_1]:  #106 (line in Coconut source)
        """
    justThere :: These a b -> Maybe b
    -- the there value of a That or a These (from Data.These.Combinators)
    """  #106 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #106 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_8(t: These_[T.Any, _coconut_typevar_B_1]) -> None:  #106 (line in Coconut source)
        if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #106 (line in Coconut source)
            pass  #106 (line in Coconut source)
        else:  #106 (line in Coconut source)
            _coconut.match_must_be_total(t)  #106 (line in Coconut source)

else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('1 t')  #110 (line in Coconut source)
    def justThere(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """
    justThere :: These a b -> Maybe b
    -- the there value of a That or a These (from Data.These.Combinators)
    """  #106 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #106 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #106 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #106 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_8:  #112 (line in Coconut source)
            if not TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut_match_args_len == 1)  #112 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], This)):  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, This):  #112 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, This, 'This', 1)  #112 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_8 = True  #112 (line in Coconut source)

            if _coconut_match_check_8:  #112 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #112 (line in Coconut source)

        if not _coconut_match_check_8:  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], That)):  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #113 (line in Coconut source)
                    y = _coconut_sentinel  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, That):  #113 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, That, 'That', 1)  #113 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_63[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_8 = True  #113 (line in Coconut source)
                if _coconut_match_check_8:  #113 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #113 (line in Coconut source)
                        y = _coconut_match_set_name_y  #113 (line in Coconut source)

            if _coconut_match_check_8:  #113 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(y)  #113 (line in Coconut source)

        if not _coconut_match_check_8:  #114 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], These)):  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                    y = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, These):  #114 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_64, These, 'These', 2)  #114 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_65[1]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_8 = True  #114 (line in Coconut source)
                if _coconut_match_check_8:  #114 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #114 (line in Coconut source)
                        y = _coconut_match_set_name_y  #114 (line in Coconut source)

            if _coconut_match_check_8:  #114 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(y)  #114 (line in Coconut source)



        if _coconut_match_check_8 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThere[B]:', _coconut_match_args)  #106 (line in Coconut source)




if TYPE_CHECKING:  #117 (line in Coconut source)
    def _from_parts(here: Maybe[T.Any], there: Maybe[T.Any]) -> T.Any:  #117 (line in Coconut source)
        """The These with here and there values from two Maybes, not both Nothing."""  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_9(here: Maybe[T.Any], there: Maybe[T.Any]) -> None:  #117 (line in Coconut source)
        if _coconut.isinstance(here, Just) and _coconut.isinstance(here, Nothing):  #117 (line in Coconut source)
            pass  #117 (line in Coconut source)
        elif _coconut.isinstance(here, Just):  #117 (line in Coconut source)
            _coconut.match_unhandled(here)  #117 (line in Coconut source)
            if _coconut.isinstance(there, Nothing) or _coconut.isinstance(there, Just):  #117 (line in Coconut source)
                pass  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(there)  #117 (line in Coconut source)
        elif _coconut.isinstance(here, Nothing):  #117 (line in Coconut source)
            _coconut.match_unhandled(here)  #117 (line in Coconut source)
            if _coconut.isinstance(there, Just) or _coconut.isinstance(there, Nothing):  #117 (line in Coconut source)
                pass  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(there)  #117 (line in Coconut source)
        else:  #117 (line in Coconut source)
            _coconut.match_must_be_total(here)  #117 (line in Coconut source)

else:  #117 (line in Coconut source)
    @_coconut_match_params('2 here, there', {"here": 'Maybe[T.Any]', "there": 'Maybe[T.Any]', "return": 'T.Any'})  #117 (line in Coconut source)
    def _from_parts(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """The These with here and there values from two Maybes, not both Nothing."""  #117 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #117 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #117 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #117 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_9:  #120 (line in Coconut source)
            if not TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_fact_4 = (_coconut_match_args_len == 2)  #120 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], Just)) and (_coconut.isinstance(_coconut_match_args[1], Nothing)):  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    x = _coconut_sentinel  #120 (line in Coconut source)
                if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #120 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1]  #120 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_66, Just)) and (_coconut.isinstance(_coconut_match_temp_67, Nothing)):  #120 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_66, Just, 'Just', 1)  #120 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, Nothing, 'Nothing', 0)  #120 (line in Coconut source)
                        if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_69 is not None):  #120 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_68[0]  #120 (line in Coconut source)
                            if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                _coconut_match_check_9 = True  #120 (line in Coconut source)
                if _coconut_match_check_9:  #120 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #120 (line in Coconut source)
                        x = _coconut_match_set_name_x  #120 (line in Coconut source)

            if _coconut_match_check_9:  #120 (line in Coconut source)

                    return This(x)  #120 (line in Coconut source)

        if not _coconut_match_check_9:  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], Nothing)) and (_coconut.isinstance(_coconut_match_args[1], Just)):  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                    y = _coconut_sentinel  #121 (line in Coconut source)
                if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #121 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[1]  #121 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_70, Nothing)) and (_coconut.isinstance(_coconut_match_temp_71, Just)):  #121 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Nothing, 'Nothing', 0)  #121 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_71, Just, 'Just', 1)  #121 (line in Coconut source)
                        if (_coconut_match_temp_72 is not None) and (_coconut_match_temp_73 is not None):  #121 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_73[0]  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_9 = True  #121 (line in Coconut source)
                if _coconut_match_check_9:  #121 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #121 (line in Coconut source)
                        y = _coconut_match_set_name_y  #121 (line in Coconut source)

            if _coconut_match_check_9:  #121 (line in Coconut source)

                    return That(y)  #121 (line in Coconut source)

        if not _coconut_match_check_9:  #122 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], Just)) and (_coconut.isinstance(_coconut_match_args[1], Just)):  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #122 (line in Coconut source)
                if TYPE_CHECKING:  #122 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                    x = _coconut_sentinel  #122 (line in Coconut source)
                    y = _coconut_sentinel  #122 (line in Coconut source)
                if _coconut_match_args_len == 2:  #122 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0]  #122 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[1]  #122 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_74, Just)) and (_coconut.isinstance(_coconut_match_temp_75, Just)):  #122 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_74, Just, 'Just', 1)  #122 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_75, Just, 'Just', 1)  #122 (line in Coconut source)
                        if (_coconut_match_temp_76 is not None) and (_coconut_match_temp_77 is not None):  #122 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_76[0]  #122 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_77[0]  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_9 = True  #122 (line in Coconut source)
                if _coconut_match_check_9:  #122 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #122 (line in Coconut source)
                        x = _coconut_match_set_name_x  #122 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #122 (line in Coconut source)
                        y = _coconut_match_set_name_y  #122 (line in Coconut source)

            if _coconut_match_check_9:  #122 (line in Coconut source)

                    return These(x, y)  #122 (line in Coconut source)

        if not _coconut_match_check_9:  #123 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], Nothing)) and (_coconut.isinstance(_coconut_match_args[1], Nothing)):  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
                if TYPE_CHECKING:  #123 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                if _coconut_match_args_len == 2:  #123 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[0]  #123 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[1]  #123 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_78, Nothing)) and (_coconut.isinstance(_coconut_match_temp_79, Nothing)):  #123 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_78, Nothing, 'Nothing', 0)  #123 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, Nothing, 'Nothing', 0)  #123 (line in Coconut source)
                        if (_coconut_match_temp_80 is not None) and (_coconut_match_temp_81 is not None):  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_9 = True  #123 (line in Coconut source)

            if _coconut_match_check_9:  #123 (line in Coconut source)

                    raise ValueError("a These needs a here value, a there value, or both")  #124 (line in Coconut source)



        if _coconut_match_check_9 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_parts:', _coconut_match_args)  #117 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #127 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #127 (line in Coconut source)
    _coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def these(on_this: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_2], on_that: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_2], on_these: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_2], t: These_[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> _coconut_typevar_C_2:  #127 (line in Coconut source)
        """
    these :: (a -> c) -> (b -> c) -> (a -> b -> c) -> These a b -> c
    -- on_these takes two arguments
    """  #127 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #127 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_10(on_this: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_2], on_that: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_2], on_these: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_2], t: These_[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> None:  #127 (line in Coconut source)
        if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #127 (line in Coconut source)
            pass  #127 (line in Coconut source)
        else:  #127 (line in Coconut source)
            _coconut.match_must_be_total(t)  #127 (line in Coconut source)

else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('4 on_this, on_that, on_these, t')  #131 (line in Coconut source)
    def these(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    these :: (a -> c) -> (b -> c) -> (a -> b -> c) -> These a b -> c
    -- on_these takes two arguments
    """  #127 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #127 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #127 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #127 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not _coconut_match_check_10:  #133 (line in Coconut source)
            if not TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_case_fact_5 = (_coconut_match_args_len == 4)  #133 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 and (_coconut.isinstance(_coconut_match_args[3], This)):  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
                _coconut_match_set_name_on_this = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #133 (line in Coconut source)
                if TYPE_CHECKING:  #133 (line in Coconut source)
                    on_this = _coconut_sentinel  #133 (line in Coconut source)
                    x = _coconut_sentinel  #133 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_this" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                    _coconut_match_set_name_on_this = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[3]  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_82, This):  #133 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_82, This, 'This', 1)  #133 (line in Coconut source)
                        if _coconut_match_temp_83 is not None:  #133 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_83[0]  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_10 = True  #133 (line in Coconut source)
                if _coconut_match_check_10:  #133 (line in Coconut source)
                    if _coconut_match_set_name_on_this is not _coconut_sentinel:  #133 (line in Coconut source)
                        on_this = _coconut_match_set_name_on_this  #133 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #133 (line in Coconut source)
                        x = _coconut_match_set_name_x  #133 (line in Coconut source)

            if _coconut_match_check_10:  #133 (line in Coconut source)

                    return _coconut_tail_call_of(on_this)(x)  #133 (line in Coconut source)

        if not _coconut_match_check_10:  #134 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 and (_coconut.isinstance(_coconut_match_args[3], That)):  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
                _coconut_match_set_name_on_that = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #134 (line in Coconut source)
                if TYPE_CHECKING:  #134 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                    on_that = _coconut_sentinel  #134 (line in Coconut source)
                    y = _coconut_sentinel  #134 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_that" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                    _coconut_match_set_name_on_that = _coconut_match_args[1]  #134 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[3]  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_84, That):  #134 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_84, That, 'That', 1)  #134 (line in Coconut source)
                        if _coconut_match_temp_85 is not None:  #134 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_85[0]  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_10 = True  #134 (line in Coconut source)
                if _coconut_match_check_10:  #134 (line in Coconut source)
                    if _coconut_match_set_name_on_that is not _coconut_sentinel:  #134 (line in Coconut source)
                        on_that = _coconut_match_set_name_on_that  #134 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #134 (line in Coconut source)
                        y = _coconut_match_set_name_y  #134 (line in Coconut source)

            if _coconut_match_check_10:  #134 (line in Coconut source)

                    return _coconut_tail_call_of(on_that)(y)  #134 (line in Coconut source)

        if not _coconut_match_check_10:  #135 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 and (_coconut.isinstance(_coconut_match_args[3], These)):  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
                _coconut_match_set_name_on_these = _coconut_sentinel  #135 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #135 (line in Coconut source)
                if TYPE_CHECKING:  #135 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                    on_these = _coconut_sentinel  #135 (line in Coconut source)
                    x = _coconut_sentinel  #135 (line in Coconut source)
                    y = _coconut_sentinel  #135 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_these" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                    _coconut_match_set_name_on_these = _coconut_match_args[2]  #135 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[3]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_86, These):  #135 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, These, 'These', 2)  #135 (line in Coconut source)
                        if _coconut_match_temp_87 is not None:  #135 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_87[0]  #135 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_87[1]  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_10 = True  #135 (line in Coconut source)
                if _coconut_match_check_10:  #135 (line in Coconut source)
                    if _coconut_match_set_name_on_these is not _coconut_sentinel:  #135 (line in Coconut source)
                        on_these = _coconut_match_set_name_on_these  #135 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #135 (line in Coconut source)
                        x = _coconut_match_set_name_x  #135 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #135 (line in Coconut source)
                        y = _coconut_match_set_name_y  #135 (line in Coconut source)

            if _coconut_match_check_10:  #135 (line in Coconut source)

                    return _coconut_tail_call_of(on_these)(x, y)  #135 (line in Coconut source)



        if _coconut_match_check_10 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def these[A, B, C]:', _coconut_match_args)  #127 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def fromThese(default_x: _coconut_typevar_A_3, default_y: _coconut_typevar_B_3, t: These_[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_3]):  #138 (line in Coconut source)
    """
    fromThese :: a -> b -> These a b -> (a, b)
    -- the pair of t's values, with the defaults for any that are missing
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(these)((lambda x: (x, default_y)), (lambda y: (default_x, y)), lambda x, y: (x, y), t)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromThese)  #138 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def mergeTheseWith(f: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_B_4], _coconut_typevar_C_3], combine: _coconut.typing.Callable[[_coconut_typevar_C_3, _coconut_typevar_C_3], _coconut_typevar_C_3], t: These_[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> _coconut_typevar_C_3:  #146 (line in Coconut source)
    """
    mergeTheseWith :: (a -> c) -> (b -> c) -> (c -> c -> c) -> These a b -> c
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(these)(f, g, lambda x, y: combine(f(x), g(y)), t)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeTheseWith)  #146 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def mergeThese(combine: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], t: These_[_coconut_typevar_A_5, _coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #153 (line in Coconut source)
    """
    mergeThese :: (a -> a -> a) -> These a a -> a
    -- the value, or both values combined
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(mergeTheseWith)(ident, ident, combine, t)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeThese)  #153 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #161 (line in Coconut source)

def partitionThese(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_6, _coconut_typevar_B_5]]) -> (_coconut.typing.Tuple[list[_coconut_typevar_A_6], list[_coconut_typevar_B_5], list[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_5])]]):  #161 (line in Coconut source)
    """
    partitionThese :: [These a b] -> ([a], [b], [(a, b)])
    -- the This values, the That values, and the These pairs
    """  #165 (line in Coconut source)
    _coconut_where_items_0 = tuple(ts)  #171 (line in Coconut source)


    return ([t.x for t in _coconut_where_items_0 if (isinstance)(t, This)], [t.y for t in _coconut_where_items_0 if (isinstance)(t, That)], [(t.x, t.y) for t in _coconut_where_items_0 if (isinstance)(t, These)])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionThese)  #161 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #166 (line in Coconut source)

def partitionHereThere(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_7, _coconut_typevar_B_6]]) -> (_coconut.typing.Tuple[list[_coconut_typevar_A_7], list[_coconut_typevar_B_6]]):  #174 (line in Coconut source)
    """
    partitionHereThere :: [These a b] -> ([a], [b])
    -- every here value, and every there value
    """  #178 (line in Coconut source)
    _coconut_where_items_1 = tuple(ts)  #183 (line in Coconut source)


    return ([t.x for t in _coconut_where_items_1 if not (isinstance)(t, That)], [t.y for t in _coconut_where_items_1 if not (isinstance)(t, This)])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionHereThere)  #174 (line in Coconut source)


def partitionEithersNE(es: _coconut.typing.Iterable[T.Any]) -> These_[T.Any, T.Any]:  #186 (line in Coconut source)
    """
    partitionEithersNE :: NonEmpty (Either a b) -> These (NonEmpty a) (NonEmpty b)
    -- the Lefts, the Rights, or both, as NonEmpty lists
    """  #190 (line in Coconut source)
    _coconut_where_lefts_0, _coconut_where_rights_0 = partitionEithers(es)  #192 (line in Coconut source)


    return _from_parts(nonEmpty(_coconut_where_lefts_0), nonEmpty(_coconut_where_rights_0))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionEithersNE)  #186 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #195 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #195 (line in Coconut source)
    _coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #195 (line in Coconut source)
    def distrThesePair(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_7]), _coconut_typevar_C_4]) -> (_coconut.typing.Tuple[These_[_coconut_typevar_A_8, _coconut_typevar_C_4], These_[_coconut_typevar_B_7, _coconut_typevar_C_4]]):  #195 (line in Coconut source)
        """
    distrThesePair :: These (a, b) c -> (These a c, These b c)
    """  #195 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_11(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_7]), _coconut_typevar_C_4]) -> None:  #195 (line in Coconut source)
        if _coconut.isinstance(t, That):  #195 (line in Coconut source)
            pass  #195 (line in Coconut source)
        elif _coconut.isinstance(t, This):  #195 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = t[0]  #195 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #195 (line in Coconut source)
        elif _coconut.isinstance(t, These):  #195 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = t[0]  #195 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #195 (line in Coconut source)
        else:  #195 (line in Coconut source)
            _coconut.match_must_be_total(t)  #195 (line in Coconut source)

else:  #195 (line in Coconut source)
    @_coconut_match_params('1 t')  #195 (line in Coconut source)
    def distrThesePair(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """
    distrThesePair :: These (a, b) c -> (These a c, These b c)
    """  #195 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #195 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #195 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #195 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
        if not _coconut_match_check_11:  #200 (line in Coconut source)
            if not TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_fact_6 = (_coconut_match_args_len == 1)  #200 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], This)):  #200 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
                _coconut_match_temp_88 = False  #200 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #200 (line in Coconut source)
                if TYPE_CHECKING:  #200 (line in Coconut source)
                    a = _coconut_sentinel  #200 (line in Coconut source)
                    b = _coconut_sentinel  #200 (line in Coconut source)
                if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[0]  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, This):  #200 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_data_fields(_coconut_match_temp_89, This, 'This', 1)  #200 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #200 (line in Coconut source)
                            _coconut_match_temp_91 = _coconut_match_temp_90[0]  #200 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_91, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_91, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_91) == 2):  #200 (line in Coconut source)
                                _coconut_match_temp_88 = _coconut.isinstance(_coconut_match_temp_91, _coconut.str_like_types)  #200 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_91[0]  #200 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_91[1]  #200 (line in Coconut source)
                                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                    _coconut_match_check_11 = True  #200 (line in Coconut source)
                if _coconut_match_check_11:  #200 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #200 (line in Coconut source)
                        a = _coconut_match_set_name_a  #200 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #200 (line in Coconut source)
                        b = _coconut_match_set_name_b  #200 (line in Coconut source)
                if _coconut_match_check_11 and (_coconut_match_temp_88):  #200 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def distrThesePair[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)

            if _coconut_match_check_11:  #200 (line in Coconut source)

                    return (This(a), This(b))  #200 (line in Coconut source)

        if not _coconut_match_check_11:  #201 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], That)):  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                    c = _coconut_sentinel  #201 (line in Coconut source)
                if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_92, That):  #201 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_match_data_fields(_coconut_match_temp_92, That, 'That', 1)  #201 (line in Coconut source)
                        if _coconut_match_temp_93 is not None:  #201 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_93[0]  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_11 = True  #201 (line in Coconut source)
                if _coconut_match_check_11:  #201 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #201 (line in Coconut source)
                        c = _coconut_match_set_name_c  #201 (line in Coconut source)

            if _coconut_match_check_11:  #201 (line in Coconut source)

                    return (That(c), That(c))  #201 (line in Coconut source)

        if not _coconut_match_check_11:  #202 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], These)):  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
                _coconut_match_temp_94 = False  #202 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #202 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #202 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #202 (line in Coconut source)
                if TYPE_CHECKING:  #202 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                    a = _coconut_sentinel  #202 (line in Coconut source)
                    b = _coconut_sentinel  #202 (line in Coconut source)
                    c = _coconut_sentinel  #202 (line in Coconut source)
                if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[0]  #202 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_95, These):  #202 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut_match_data_fields(_coconut_match_temp_95, These, 'These', 2)  #202 (line in Coconut source)
                        if _coconut_match_temp_96 is not None:  #202 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut_match_temp_96[0]  #202 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_96[1]  #202 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_97, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_97) == 2):  #202 (line in Coconut source)
                                _coconut_match_temp_94 = _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)  #202 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_97[0]  #202 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_97[1]  #202 (line in Coconut source)
                                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                                    _coconut_match_check_11 = True  #202 (line in Coconut source)
                if _coconut_match_check_11:  #202 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #202 (line in Coconut source)
                        a = _coconut_match_set_name_a  #202 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #202 (line in Coconut source)
                        b = _coconut_match_set_name_b  #202 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #202 (line in Coconut source)
                        c = _coconut_match_set_name_c  #202 (line in Coconut source)
                if _coconut_match_check_11 and (_coconut_match_temp_94):  #202 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def distrThesePair[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)

            if _coconut_match_check_11:  #202 (line in Coconut source)

                    return (These(a, c), These(b, c))  #202 (line in Coconut source)



        if _coconut_match_check_11 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def distrThesePair[A, B, C]:', _coconut_match_args)  #195 (line in Coconut source)




def undistrThesePair(pair: (_coconut.typing.Tuple[These_[T.Any, T.Any], These_[T.Any, T.Any]])) -> These_[T.Any, T.Any]:  #205 (line in Coconut source)
    """
    undistrThesePair :: (These a c, These b c) -> These (a, b) c
    -- a pair of heres when both have one, and the first there there is
    """  #209 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_second_0 = pair  #214 (line in Coconut source)


    return _from_parts(liftA2(lambda a, b: (a, b), justHere(_coconut_where_first_0), justHere(_coconut_where_second_0)), (alt)(justThere(_coconut_where_first_0), justThere(_coconut_where_second_0)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(undistrThesePair)  #205 (line in Coconut source)


def distrPairThese(pair: (_coconut.typing.Tuple[These_[T.Any, T.Any], T.Any])) -> These_[T.Any, T.Any]:  #217 (line in Coconut source)
    """
    distrPairThese :: (These a b, c) -> These (a, c) (b, c)
    """  #220 (line in Coconut source)
    _coconut_where_t_0, _coconut_where_c_0 = pair  #222 (line in Coconut source)


    return _coconut_where_t_0.__bimap__(lambda a: (a, _coconut_where_c_0), lambda b: (b, _coconut_where_c_0))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distrPairThese)  #217 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #225 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #225 (line in Coconut source)
    _coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #225 (line in Coconut source)
    def undistrPairThese(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_C_5]), (_coconut.typing.Tuple[_coconut_typevar_B_8, _coconut_typevar_C_5])]) -> (_coconut.typing.Tuple[These_[_coconut_typevar_A_9, _coconut_typevar_B_8], _coconut_typevar_C_5]):  #225 (line in Coconut source)
        """
    undistrPairThese :: These (a, c) (b, c) -> (These a b, c)
    """  #225 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #225 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_12(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_C_5]), (_coconut.typing.Tuple[_coconut_typevar_B_8, _coconut_typevar_C_5])]) -> None:  #225 (line in Coconut source)
        if _coconut.isinstance(t, This):  #225 (line in Coconut source)
            _coconut_exhaustiveness_field_2 = t[0]  #225 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #225 (line in Coconut source)
        elif _coconut.isinstance(t, That):  #225 (line in Coconut source)
            _coconut_exhaustiveness_field_3 = t[0]  #225 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_3) == 2:  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_3, _coconut_exhaustiveness_field_3 if not _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #225 (line in Coconut source)
        elif _coconut.isinstance(t, These):  #225 (line in Coconut source)
            _coconut_exhaustiveness_field_4 = t[0]  #225 (line in Coconut source)
            _coconut_exhaustiveness_field_5 = t[1]  #225 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 2:  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_5) == 2:  #225 (line in Coconut source)
                    pass  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_5, _coconut_exhaustiveness_field_5 if not _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_4, _coconut_exhaustiveness_field_4 if not _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #225 (line in Coconut source)
        else:  #225 (line in Coconut source)
            _coconut.match_must_be_total(t)  #225 (line in Coconut source)

else:  #225 (line in Coconut source)
    @_coconut_match_params('1 t')  #225 (line in Coconut source)
    def undistrPairThese(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """
    undistrPairThese :: These (a, c) (b, c) -> (These a b, c)
    """  #225 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #225 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #225 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #225 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
        if not _coconut_match_check_12:  #230 (line in Coconut source)
            if not TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_fact_7 = (_coconut_match_args_len == 1)  #230 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], This)):  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
                _coconut_match_temp_98 = False  #230 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    a = _coconut_sentinel  #230 (line in Coconut source)
                    c = _coconut_sentinel  #230 (line in Coconut source)
                if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[0]  #230 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_99, This):  #230 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_match_data_fields(_coconut_match_temp_99, This, 'This', 1)  #230 (line in Coconut source)
                        if _coconut_match_temp_100 is not None:  #230 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_match_temp_100[0]  #230 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_101, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_101, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_101) == 2):  #230 (line in Coconut source)
                                _coconut_match_temp_98 = _coconut.isinstance(_coconut_match_temp_101, _coconut.str_like_types)  #230 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_101[0]  #230 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_101[1]  #230 (line in Coconut source)
                                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                    _coconut_match_check_12 = True  #230 (line in Coconut source)
                if _coconut_match_check_12:  #230 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #230 (line in Coconut source)
                        a = _coconut_match_set_name_a  #230 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #230 (line in Coconut source)
                        c = _coconut_match_set_name_c  #230 (line in Coconut source)
                if _coconut_match_check_12 and (_coconut_match_temp_98):  #230 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def undistrPairThese[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)

            if _coconut_match_check_12:  #230 (line in Coconut source)

                    return (This(a), c)  #230 (line in Coconut source)

        if not _coconut_match_check_12:  #231 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], That)):  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
                _coconut_match_temp_102 = False  #231 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                    b = _coconut_sentinel  #231 (line in Coconut source)
                    c = _coconut_sentinel  #231 (line in Coconut source)
                if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[0]  #231 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_103, That):  #231 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_match_data_fields(_coconut_match_temp_103, That, 'That', 1)  #231 (line in Coconut source)
                        if _coconut_match_temp_104 is not None:  #231 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut_match_temp_104[0]  #231 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_105, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_105, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_105) == 2):  #231 (line in Coconut source)
                                _coconut_match_temp_102 = _coconut.isinstance(_coconut_match_temp_105, _coconut.str_like_types)  #231 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_105[0]  #231 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_105[1]  #231 (line in Coconut source)
                                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                    _coconut_match_check_12 = True  #231 (line in Coconut source)
                if _coconut_match_check_12:  #231 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #231 (line in Coconut source)
                        b = _coconut_match_set_name_b  #231 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #231 (line in Coconut source)
                        c = _coconut_match_set_name_c  #231 (line in Coconut source)
                if _coconut_match_check_12 and (_coconut_match_temp_102):  #231 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def undistrPairThese[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)

            if _coconut_match_check_12:  #231 (line in Coconut source)

                    return (That(b), c)  #231 (line in Coconut source)

        if not _coconut_match_check_12:  #232 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], These)):  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
                _coconut_match_temp_106 = False  #232 (line in Coconut source)
                _coconut_match_temp_107 = False  #232 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #232 (line in Coconut source)
                if TYPE_CHECKING:  #232 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                    a = _coconut_sentinel  #232 (line in Coconut source)
                    c = _coconut_sentinel  #232 (line in Coconut source)
                    b = _coconut_sentinel  #232 (line in Coconut source)
                if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[0]  #232 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_108, These):  #232 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_match_data_fields(_coconut_match_temp_108, These, 'These', 2)  #232 (line in Coconut source)
                        if _coconut_match_temp_109 is not None:  #232 (line in Coconut source)
                            _coconut_match_temp_110 = _coconut_match_temp_109[0]  #232 (line in Coconut source)
                            _coconut_match_temp_111 = _coconut_match_temp_109[1]  #232 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_110, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_110) == 2) and ((_coconut.isinstance(_coconut_match_temp_111, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_111, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_111) == 2):  #232 (line in Coconut source)
                                _coconut_match_temp_106 = _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)  #232 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_110[0]  #232 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_110[1]  #232 (line in Coconut source)
                                _coconut_match_temp_107 = _coconut.isinstance(_coconut_match_temp_111, _coconut.str_like_types)  #232 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_111[0]  #232 (line in Coconut source)
                                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                    _coconut_match_check_12 = True  #232 (line in Coconut source)
                if _coconut_match_check_12:  #232 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #232 (line in Coconut source)
                        a = _coconut_match_set_name_a  #232 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #232 (line in Coconut source)
                        c = _coconut_match_set_name_c  #232 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #232 (line in Coconut source)
                        b = _coconut_match_set_name_b  #232 (line in Coconut source)
                if _coconut_match_check_12 and (_coconut_match_temp_106 or _coconut_match_temp_107):  #232 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def undistrPairThese[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)

            if _coconut_match_check_12:  #232 (line in Coconut source)

                    return (These(a, b), c)  #232 (line in Coconut source)



        if _coconut_match_check_12 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def undistrPairThese[A, B, C]:', _coconut_match_args)  #225 (line in Coconut source)




__all__ = ["These_", "This", "That", "These", "these", "fromThese", "mergeThese", "mergeTheseWith", "partitionThese", "partitionHereThere", "partitionEithersNE", "distrThesePair", "undistrThesePair", "distrPairThese", "undistrPairThese"]  #235 (line in Coconut source)
