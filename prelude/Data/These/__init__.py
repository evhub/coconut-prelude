#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d991ee4

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.deriving import Ord  #23 (line in Coconut source)
from prelude.base.deriving import Read  #23 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import nonEmpty  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_These_: 'These_[_coconut.typing.Any, _coconut.typing.Any]'  #30 (line in Coconut source)
@deriving(Ord, Read)  #29 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('These_'))  #30 (line in Coconut source)
class _coconut_union_These_(_coconut.union_base, Monadic[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
    """
    data These a b = This a | That b | These a b
        deriving (Eq, Ord, Show, Read)
    -- the type is These_ (a union's variants are bound beside it, and
    --  one of them is These); the "here" value is .x, the "there" one .y
    """  #36 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_These_[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_These_[_coconut.typing.Any, _coconut.typing.Any]]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('This', 'That', 'These')  #30 (line in Coconut source)

    @staticmethod  #42 (line in Coconut source)
    def __pure__(y: T.Any) -> These_[T.Any, T.Any]:  #43 (line in Coconut source)
        return That(y)  #43 (line in Coconut source)


    if TYPE_CHECKING:  #45 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> These_[_coconut_typevar_A_0, _coconut_typevar_C_0]:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #45 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #45 (line in Coconut source)
                    pass  #45 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #45 (line in Coconut source)
            if _coconut.isinstance(self, This):  #47 (line in Coconut source)
                _coconut_case_x_0 = self.x  #47 (line in Coconut source)
                return This(_coconut_case_x_0)  #47 (line in Coconut source)
            if _coconut.isinstance(self, That):  #48 (line in Coconut source)
                _coconut_case_y_0 = self.y  #48 (line in Coconut source)
                return That(func(_coconut_case_y_0))  #48 (line in Coconut source)
            if _coconut.isinstance(self, These):  #49 (line in Coconut source)
                _coconut_case_x_1 = self.x  #49 (line in Coconut source)
                _coconut_case_y_1 = self.y  #49 (line in Coconut source)
                return These(_coconut_case_x_1, func(_coconut_case_y_1))  #49 (line in Coconut source)

            raise _coconut.NotImplementedError  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #45 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #45 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #45 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
            if not _coconut_match_check_0:  #47 (line in Coconut source)
                if _coconut_match_args_len == 2:  #47 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, This):  #47 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, This, 'This', 1)  #47 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    x = _coconut_match_set_name_x  #47 (line in Coconut source)

                    return This(x)  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, That):  #48 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_2, That, 'That', 1)  #48 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #48 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_4[0]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    y = _coconut_match_set_name_y  #48 (line in Coconut source)
                    func = _coconut_match_set_name_func  #48 (line in Coconut source)

                    return That(func(y))  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, These):  #49 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, These, 'These', 2)  #49 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #49 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #49 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_7[1]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    x = _coconut_match_set_name_x  #49 (line in Coconut source)
                    y = _coconut_match_set_name_y  #49 (line in Coconut source)
                    func = _coconut_match_set_name_func  #49 (line in Coconut source)

                    return These(x, func(y))  #49 (line in Coconut source)


            if _coconut_match_check_0 is False:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[C]:', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




    if TYPE_CHECKING:  #51 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_1], g: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_D_0]) -> These_[_coconut_typevar_C_1, _coconut_typevar_D_0]:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #51 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #51 (line in Coconut source)
                    pass  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #51 (line in Coconut source)
            if _coconut.isinstance(self, This):  #53 (line in Coconut source)
                _coconut_case_x_2 = self.x  #53 (line in Coconut source)
                return This(f(_coconut_case_x_2))  #53 (line in Coconut source)
            if _coconut.isinstance(self, That):  #54 (line in Coconut source)
                _coconut_case_y_2 = self.y  #54 (line in Coconut source)
                return That(g(_coconut_case_y_2))  #54 (line in Coconut source)
            if _coconut.isinstance(self, These):  #55 (line in Coconut source)
                _coconut_case_x_3 = self.x  #55 (line in Coconut source)
                _coconut_case_y_3 = self.y  #55 (line in Coconut source)
                return These(f(_coconut_case_x_3), g(_coconut_case_y_3))  #55 (line in Coconut source)

            raise _coconut.NotImplementedError  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        @_coconut_match_params('1 self, f, g')  #51 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
            if not _coconut_match_check_1:  #53 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, This):  #53 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, This, 'This', 1)  #53 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_1 = True  #53 (line in Coconut source)
                if _coconut_match_check_1:  #53 (line in Coconut source)
                    x = _coconut_match_set_name_x  #53 (line in Coconut source)
                    f = _coconut_match_set_name_f  #53 (line in Coconut source)

                    return This(f(x))  #53 (line in Coconut source)

            if not _coconut_match_check_1:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, That):  #54 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, That, 'That', 1)  #54 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_11  #54 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_12[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_1 = True  #54 (line in Coconut source)
                if _coconut_match_check_1:  #54 (line in Coconut source)
                    y = _coconut_match_set_name_y  #54 (line in Coconut source)
                    g = _coconut_match_set_name_g  #54 (line in Coconut source)

                    return That(g(y))  #54 (line in Coconut source)

            if not _coconut_match_check_1:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #55 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, These):  #55 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_13, These, 'These', 2)  #55 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_14  #55 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_15  #55 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #55 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_16[1]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_1 = True  #55 (line in Coconut source)
                if _coconut_match_check_1:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    y = _coconut_match_set_name_y  #55 (line in Coconut source)
                    f = _coconut_match_set_name_f  #55 (line in Coconut source)
                    g = _coconut_match_set_name_g  #55 (line in Coconut source)

                    return These(f(x), g(y))  #55 (line in Coconut source)


            if _coconut_match_check_1 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__[C, D]:', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    if TYPE_CHECKING:  #57 (line in Coconut source)
        @_coconut_tco  #57 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #57 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #57 (line in Coconut source)
                    pass  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #57 (line in Coconut source)
            if _coconut.isinstance(self, This):  #59 (line in Coconut source)
                _coconut_case_x_4 = self.x  #59 (line in Coconut source)
                return This(_coconut_case_x_4)  #59 (line in Coconut source)
            if _coconut.isinstance(self, That):  #60 (line in Coconut source)
                _coconut_case_y_4 = self.y  #60 (line in Coconut source)
                return func(_coconut_case_y_4)  #60 (line in Coconut source)
# This(x) <> r mappends the heres and keeps r's there
            if _coconut.isinstance(self, These):  #62 (line in Coconut source)
                _coconut_case_x_5 = self.x  #62 (line in Coconut source)
                _coconut_case_y_5 = self.y  #62 (line in Coconut source)
                return mappend(This(_coconut_case_x_5), func(_coconut_case_y_5))  #62 (line in Coconut source)

            raise _coconut.NotImplementedError  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        @_coconut_tco  #57 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #58 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #57 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
            if not _coconut_match_check_2:  #59 (line in Coconut source)
                if _coconut_match_args_len == 2:  #59 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, This):  #59 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, This, 'This', 1)  #59 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_2 = True  #59 (line in Coconut source)
                if _coconut_match_check_2:  #59 (line in Coconut source)
                    x = _coconut_match_set_name_x  #59 (line in Coconut source)

                    return This(x)  #59 (line in Coconut source)

            if not _coconut_match_check_2:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, That):  #60 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, That, 'That', 1)  #60 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_20  #60 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_21[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_2 = True  #60 (line in Coconut source)
                if _coconut_match_check_2:  #60 (line in Coconut source)
                    y = _coconut_match_set_name_y  #60 (line in Coconut source)
                    func = _coconut_match_set_name_func  #60 (line in Coconut source)

                    return _coconut_tail_call_of(func)(y)  #60 (line in Coconut source)


            if not _coconut_match_check_2:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #62 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, These):  #62 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, These, 'These', 2)  #62 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_23  #62 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #62 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #62 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_24[1]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_2 = True  #62 (line in Coconut source)
                if _coconut_match_check_2:  #62 (line in Coconut source)
                    x = _coconut_match_set_name_x  #62 (line in Coconut source)
                    y = _coconut_match_set_name_y  #62 (line in Coconut source)
                    func = _coconut_match_set_name_func  #62 (line in Coconut source)

                    return _coconut_tail_call_of(mappend)(This(x), func(y))  #62 (line in Coconut source)


            if _coconut_match_check_2 is False:  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__:', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




    @_coconut_tco  #64 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
# the heres and the theres combine separately, as Maybes
        return _coconut_tail_call_of(_from_parts)(mappend(justHere(self), justHere(other)), mappend(justThere(self), justThere(other)))  #66 (line in Coconut source)


    if TYPE_CHECKING:  #68 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #68 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #68 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #68 (line in Coconut source)
                    pass  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #68 (line in Coconut source)
            if _coconut.isinstance(self, This):  #70 (line in Coconut source)
                return []  #70 (line in Coconut source)
            if _coconut.isinstance(self, That):  #71 (line in Coconut source)
                _coconut_case_y_6 = self.y  #71 (line in Coconut source)
                return [_coconut_case_y_6,]  #71 (line in Coconut source)
            if _coconut.isinstance(self, These):  #72 (line in Coconut source)
                _coconut_case_y_7 = self.y  #72 (line in Coconut source)
                return [_coconut_case_y_7,]  #72 (line in Coconut source)

            raise _coconut.NotImplementedError  #68 (line in Coconut source)
    else:  #68 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_B_0]'}, classdict=_coconut.locals())  #68 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #68 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #68 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #68 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
            if not _coconut_match_check_3:  #70 (line in Coconut source)
                if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, This):  #70 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, This, 'This', 1)  #70 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_3 = True  #70 (line in Coconut source)
                if _coconut_match_check_3:  #70 (line in Coconut source)

                    return []  #70 (line in Coconut source)

            if not _coconut_match_check_3:  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #71 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, That):  #71 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, That, 'That', 1)  #71 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #71 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_28[0]  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_3 = True  #71 (line in Coconut source)
                if _coconut_match_check_3:  #71 (line in Coconut source)
                    y = _coconut_match_set_name_y  #71 (line in Coconut source)

                    return [y,]  #71 (line in Coconut source)

            if not _coconut_match_check_3:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, These):  #72 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, These, 'These', 2)  #72 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_30[1]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_3 = True  #72 (line in Coconut source)
                if _coconut_match_check_3:  #72 (line in Coconut source)
                    y = _coconut_match_set_name_y  #72 (line in Coconut source)

                    return [y,]  #72 (line in Coconut source)


            if _coconut_match_check_3 is False:  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




    if TYPE_CHECKING:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #74 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #74 (line in Coconut source)
                    pass  #74 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #74 (line in Coconut source)
            if _coconut.isinstance(self, This):  #76 (line in Coconut source)
                t = self  #76 (line in Coconut source)
                return pure(t)  #76 (line in Coconut source)
            if _coconut.isinstance(self, That):  #77 (line in Coconut source)
                _coconut_case_y_8 = self.y  #77 (line in Coconut source)
                return fmap(That, func(_coconut_case_y_8))  #77 (line in Coconut source)
            if _coconut.isinstance(self, These):  #78 (line in Coconut source)
                x = self.x  #78 (line in Coconut source)
                _coconut_case_y_9 = self.y  #78 (line in Coconut source)
                return fmap(_coconut_partial(These, x), func(_coconut_case_y_9))  #78 (line in Coconut source)

            raise _coconut.NotImplementedError  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #75 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
            if not _coconut_match_check_4:  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("t" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, This):  #76 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, This, 'This', 1)  #76 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_4 = True  #76 (line in Coconut source)
                if _coconut_match_check_4:  #76 (line in Coconut source)
                    t = _coconut_match_set_name_t  #76 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(t)  #76 (line in Coconut source)

            if not _coconut_match_check_4:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, That):  #77 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, That, 'That', 1)  #77 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_34  #77 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_35[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_4 = True  #77 (line in Coconut source)
                if _coconut_match_check_4:  #77 (line in Coconut source)
                    y = _coconut_match_set_name_y  #77 (line in Coconut source)
                    func = _coconut_match_set_name_func  #77 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(That, func(y))  #77 (line in Coconut source)

            if not _coconut_match_check_4:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, These):  #78 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_36, These, 'These', 2)  #78 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_37  #78 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_38[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_38[1]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_4 = True  #78 (line in Coconut source)
                if _coconut_match_check_4:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)
                    y = _coconut_match_set_name_y  #78 (line in Coconut source)
                    func = _coconut_match_set_name_func  #78 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(_coconut_partial(These, x), func(y))  #78 (line in Coconut source)


            if _coconut_match_check_4 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




    if TYPE_CHECKING:  #80 (line in Coconut source)
        def __bitoList__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> T.Tuple[T.Any, ...]:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #80 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #80 (line in Coconut source)
                    pass  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #80 (line in Coconut source)
            if _coconut.isinstance(self, This):  #82 (line in Coconut source)
                _coconut_case_x_6 = self.x  #82 (line in Coconut source)
                return (Left(_coconut_case_x_6),)  #82 (line in Coconut source)
            if _coconut.isinstance(self, That):  #83 (line in Coconut source)
                _coconut_case_y_10 = self.y  #83 (line in Coconut source)
                return (Right(_coconut_case_y_10),)  #83 (line in Coconut source)
            if _coconut.isinstance(self, These):  #84 (line in Coconut source)
                _coconut_case_x_7 = self.x  #84 (line in Coconut source)
                _coconut_case_y_11 = self.y  #84 (line in Coconut source)
                return (Left(_coconut_case_x_7), Right(_coconut_case_y_11))  #84 (line in Coconut source)

            raise _coconut.NotImplementedError  #80 (line in Coconut source)
    else:  #80 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Tuple[T.Any, ...]'}, classdict=_coconut.locals())  #80 (line in Coconut source)
        def __bitoList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #80 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #80 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
            if not _coconut_match_check_5:  #82 (line in Coconut source)
                if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #82 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, This):  #82 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, This, 'This', 1)  #82 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_40[0]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_5 = True  #82 (line in Coconut source)
                if _coconut_match_check_5:  #82 (line in Coconut source)
                    x = _coconut_match_set_name_x  #82 (line in Coconut source)

                    return (Left(x),)  #82 (line in Coconut source)

            if not _coconut_match_check_5:  #83 (line in Coconut source)
                if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, That):  #83 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, That, 'That', 1)  #83 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_42[0]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_5 = True  #83 (line in Coconut source)
                if _coconut_match_check_5:  #83 (line in Coconut source)
                    y = _coconut_match_set_name_y  #83 (line in Coconut source)

                    return (Right(y),)  #83 (line in Coconut source)

            if not _coconut_match_check_5:  #84 (line in Coconut source)
                if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, These):  #84 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, These, 'These', 2)  #84 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_44[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_44[1]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_5 = True  #84 (line in Coconut source)
                if _coconut_match_check_5:  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)
                    y = _coconut_match_set_name_y  #84 (line in Coconut source)

                    return (Left(x), Right(y))  #84 (line in Coconut source)


            if _coconut_match_check_5 is False:  #80 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitoList__:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




    if TYPE_CHECKING:  #86 (line in Coconut source)
        @_coconut_tco  #86 (line in Coconut source)
        def __bitraverse__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], g: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #86 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #86 (line in Coconut source)
                    pass  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #86 (line in Coconut source)
            if _coconut.isinstance(self, This):  #88 (line in Coconut source)
                _coconut_case_x_8 = self.x  #88 (line in Coconut source)
                return fmap(This, f(_coconut_case_x_8))  #88 (line in Coconut source)
            if _coconut.isinstance(self, That):  #89 (line in Coconut source)
                _coconut_case_y_12 = self.y  #89 (line in Coconut source)
                return fmap(That, g(_coconut_case_y_12))  #89 (line in Coconut source)
            if _coconut.isinstance(self, These):  #90 (line in Coconut source)
                _coconut_case_x_9 = self.x  #90 (line in Coconut source)
                _coconut_case_y_13 = self.y  #90 (line in Coconut source)
                return liftA2(These, f(_coconut_case_x_9), g(_coconut_case_y_13))  #90 (line in Coconut source)


            raise _coconut.NotImplementedError  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        @_coconut_tco  #86 (line in Coconut source)
        @_coconut_match_params('1 self, f, g', {"f": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "g": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #87 (line in Coconut source)
        def __bitraverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
            if not _coconut_match_check_6:  #88 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, This):  #88 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, This, 'This', 1)  #88 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_46[0]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_6 = True  #88 (line in Coconut source)
                if _coconut_match_check_6:  #88 (line in Coconut source)
                    x = _coconut_match_set_name_x  #88 (line in Coconut source)
                    f = _coconut_match_set_name_f  #88 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(This, f(x))  #88 (line in Coconut source)

            if not _coconut_match_check_6:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #89 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, That):  #89 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_47, That, 'That', 1)  #89 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_48  #89 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #89 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_49[0]  #89 (line in Coconut source)
                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                _coconut_match_check_6 = True  #89 (line in Coconut source)
                if _coconut_match_check_6:  #89 (line in Coconut source)
                    y = _coconut_match_set_name_y  #89 (line in Coconut source)
                    g = _coconut_match_set_name_g  #89 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(That, g(y))  #89 (line in Coconut source)

            if not _coconut_match_check_6:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #90 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, These):  #90 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_50, These, 'These', 2)  #90 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_51  #90 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_52  #90 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_53[0]  #90 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_53[1]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_6 = True  #90 (line in Coconut source)
                if _coconut_match_check_6:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)
                    y = _coconut_match_set_name_y  #90 (line in Coconut source)
                    f = _coconut_match_set_name_f  #90 (line in Coconut source)
                    g = _coconut_match_set_name_g  #90 (line in Coconut source)

                    return _coconut_tail_call_of(liftA2)(These, f(x), g(y))  #90 (line in Coconut source)



            if _coconut_match_check_6 is False:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitraverse__:', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #30 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_This(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #37 (line in Coconut source)
        __match_args__ = ('x',)  #37 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0') -> 'This[_coconut_typevar_A_0, _coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_This(_coconut.typing.NamedTuple("This", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class This(_coconut_union_These_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_This[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant, Monadic[_coconut_typevar_B_0]):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('x',)  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        x: _coconut_typevar_A_0  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_That(_coconut.typing.Tuple['_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
        __match_args__ = ('y',)  #38 (line in Coconut source)
        def __new__(cls, y: '_coconut_typevar_B_0') -> 'That[_coconut.typing.Any, _coconut_typevar_B_0]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def y(self) -> '_coconut_typevar_B_0':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_That(_coconut.typing.NamedTuple("That", [("y", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class That(_coconut_union_These_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_That[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant, Monadic[_coconut_typevar_B_0]):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('y',)  #38 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        y: _coconut_typevar_B_0  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('y',))  #38 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_These(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
        __match_args__ = ('x', 'y')  #39 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_B_0'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def y(self) -> '_coconut_typevar_B_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_These(_coconut.typing.NamedTuple("These", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class These(_coconut_union_These_[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_These[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant, Monadic[_coconut_typevar_B_0]):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('x', 'y')  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        x: _coconut_typevar_A_0  #39 (line in Coconut source)
        y: _coconut_typevar_B_0  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #39 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    These_ = _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_These_.__union_variants__ = (This, That, These)  #30 (line in Coconut source)
    _coconut_union_These_.__union__ = _coconut_union_These_  #30 (line in Coconut source)
    These_ = _coconut_union_These_  #30 (line in Coconut source)

if TYPE_CHECKING:  #93 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def justHere(t: These_[_coconut_typevar_A_1, T.Any]) -> Maybe[_coconut_typevar_A_1]:  #93 (line in Coconut source)
        """
    justHere :: These a b -> Maybe a
    -- the here value of a This or a These (from Data.These.Combinators)
    """  #93 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #93 (line in Coconut source)
            if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #93 (line in Coconut source)
                pass  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                _coconut.match_must_be_total(t)  #93 (line in Coconut source)
        if _coconut.isinstance(t, This):  #99 (line in Coconut source)
            _coconut_case_x_10 = t.x  #99 (line in Coconut source)
            return Just(_coconut_case_x_10)  #99 (line in Coconut source)
        if _coconut.isinstance(t, That):  #100 (line in Coconut source)
            return Nothing()  #100 (line in Coconut source)
        if _coconut.isinstance(t, These):  #101 (line in Coconut source)
            _coconut_case_x_11 = t.x  #101 (line in Coconut source)
            return Just(_coconut_case_x_11)  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('1 t')  #97 (line in Coconut source)
    def justHere(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    justHere :: These a b -> Maybe a
    -- the here value of a This or a These (from Data.These.Combinators)
    """  #93 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_7:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, This):  #99 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, This, 'This', 1)  #99 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_7 = True  #99 (line in Coconut source)
            if _coconut_match_check_7:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #99 (line in Coconut source)

        if not _coconut_match_check_7:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, That):  #100 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, That, 'That', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_7 = True  #100 (line in Coconut source)
            if _coconut_match_check_7:  #100 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #100 (line in Coconut source)

        if not _coconut_match_check_7:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, These):  #101 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, These, 'These', 2)  #101 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_7 = True  #101 (line in Coconut source)
            if _coconut_match_check_7:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #101 (line in Coconut source)



        if _coconut_match_check_7 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justHere[A]:', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def justThere(t: These_[T.Any, _coconut_typevar_B_1]) -> Maybe[_coconut_typevar_B_1]:  #104 (line in Coconut source)
        """
    justThere :: These a b -> Maybe b
    -- the there value of a That or a These (from Data.These.Combinators)
    """  #104 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #104 (line in Coconut source)
            if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #104 (line in Coconut source)
                pass  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(t)  #104 (line in Coconut source)
        if _coconut.isinstance(t, This):  #110 (line in Coconut source)
            return Nothing()  #110 (line in Coconut source)
        if _coconut.isinstance(t, That):  #111 (line in Coconut source)
            _coconut_case_y_14 = t.y  #111 (line in Coconut source)
            return Just(_coconut_case_y_14)  #111 (line in Coconut source)
        if _coconut.isinstance(t, These):  #112 (line in Coconut source)
            _coconut_case_y_15 = t.y  #112 (line in Coconut source)
            return Just(_coconut_case_y_15)  #112 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('1 t')  #108 (line in Coconut source)
    def justThere(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    justThere :: These a b -> Maybe b
    -- the there value of a That or a These (from Data.These.Combinators)
    """  #104 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_8:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, This):  #110 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, This, 'This', 1)  #110 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_8 = True  #110 (line in Coconut source)
            if _coconut_match_check_8:  #110 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #110 (line in Coconut source)

        if not _coconut_match_check_8:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, That):  #111 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, That, 'That', 1)  #111 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_63[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_8 = True  #111 (line in Coconut source)
            if _coconut_match_check_8:  #111 (line in Coconut source)
                y = _coconut_match_set_name_y  #111 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y)  #111 (line in Coconut source)

        if not _coconut_match_check_8:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, These):  #112 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_64, These, 'These', 2)  #112 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_65[1]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_8 = True  #112 (line in Coconut source)
            if _coconut_match_check_8:  #112 (line in Coconut source)
                y = _coconut_match_set_name_y  #112 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y)  #112 (line in Coconut source)



        if _coconut_match_check_8 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThere[B]:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #115 (line in Coconut source)
    def _from_parts(here: Maybe[T.Any], there: Maybe[T.Any]) -> T.Any:  #115 (line in Coconut source)
        """The These with here and there values from two Maybes, not both Nothing."""  #115 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #115 (line in Coconut source)
            if _coconut.isinstance(here, _coconut.unhandled_data_type(Just, 1)[0] or Just) and _coconut.isinstance(here, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #115 (line in Coconut source)
                pass  #115 (line in Coconut source)
            elif _coconut.isinstance(here, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #115 (line in Coconut source)
                _coconut.match_unhandled(here)  #115 (line in Coconut source)
                if _coconut.isinstance(there, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(there, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #115 (line in Coconut source)
                    pass  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut.match_must_be_total(there)  #115 (line in Coconut source)
            elif _coconut.isinstance(here, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #115 (line in Coconut source)
                _coconut.match_unhandled(here)  #115 (line in Coconut source)
                if _coconut.isinstance(there, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(there, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #115 (line in Coconut source)
                    pass  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut.match_must_be_total(there)  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                _coconut.match_must_be_total(here)  #115 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_item_0 = here  #118 (line in Coconut source)
        _coconut_case_item_1 = there  #118 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #118 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #118 (line in Coconut source)
            _coconut_case_x_12 = _coconut.fields_of(Just)(_coconut_case_item_0)[0]  #118 (line in Coconut source)
            return This(_coconut_case_x_12)  #118 (line in Coconut source)
        _coconut_case_item_2 = here  #119 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        _coconut_case_item_3 = there  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Just)  #119 (line in Coconut source)
            _coconut_case_y_16 = _coconut.fields_of(Just)(_coconut_case_item_3)[0]  #119 (line in Coconut source)
            return That(_coconut_case_y_16)  #119 (line in Coconut source)
        _coconut_case_item_4 = here  #120 (line in Coconut source)
        _coconut_case_item_5 = there  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Just)  #120 (line in Coconut source)
            _coconut_case_x_13 = _coconut.fields_of(Just)(_coconut_case_item_4)[0]  #120 (line in Coconut source)
            _coconut_case_y_17 = _coconut.fields_of(Just)(_coconut_case_item_5)[0]  #120 (line in Coconut source)
            return These(_coconut_case_x_13, _coconut_case_y_17)  #120 (line in Coconut source)
        _coconut_case_item_6 = here  #121 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        _coconut_case_item_7 = there  #121 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.bool():  #121 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_2)  #121 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_3)  #121 (line in Coconut source)
            raise ValueError("a These needs a here value, a there value, or both")  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_match_params('2 here, there', {"here": 'Maybe[T.Any]', "there": 'Maybe[T.Any]', "return": 'T.Any'})  #115 (line in Coconut source)
    def _from_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """The These with here and there values from two Maybes, not both Nothing."""  #115 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not _coconut_match_check_9:  #118 (line in Coconut source)
            if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_66, Just)) and (_coconut.isinstance(_coconut_match_temp_67, Nothing)):  #118 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_66, Just, 'Just', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_69 is not None):  #118 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_68[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_9 = True  #118 (line in Coconut source)
            if _coconut_match_check_9:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)

                return This(x)  #118 (line in Coconut source)

        if not _coconut_match_check_9:  #119 (line in Coconut source)
            if _coconut_match_args_len == 2:  #119 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1]  #119 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_70, Nothing)) and (_coconut.isinstance(_coconut_match_temp_71, Just)):  #119 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_71, Just, 'Just', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if (_coconut_match_temp_72 is not None) and (_coconut_match_temp_73 is not None):  #119 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_73[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_9 = True  #119 (line in Coconut source)
            if _coconut_match_check_9:  #119 (line in Coconut source)
                y = _coconut_match_set_name_y  #119 (line in Coconut source)

                return That(y)  #119 (line in Coconut source)

        if not _coconut_match_check_9:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1]  #120 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_74, Just)) and (_coconut.isinstance(_coconut_match_temp_75, Just)):  #120 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_74, Just, 'Just', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_75, Just, 'Just', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if (_coconut_match_temp_76 is not None) and (_coconut_match_temp_77 is not None):  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_76[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_77[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_9 = True  #120 (line in Coconut source)
            if _coconut_match_check_9:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                y = _coconut_match_set_name_y  #120 (line in Coconut source)

                return These(x, y)  #120 (line in Coconut source)

        if not _coconut_match_check_9:  #121 (line in Coconut source)
            if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #121 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_78, Nothing)) and (_coconut.isinstance(_coconut_match_temp_79, Nothing)):  #121 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_78, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if (_coconut_match_temp_80 is not None) and (_coconut_match_temp_81 is not None):  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_9 = True  #121 (line in Coconut source)
            if _coconut_match_check_9:  #121 (line in Coconut source)

                raise ValueError("a These needs a here value, a there value, or both")  #122 (line in Coconut source)



        if _coconut_match_check_9 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_parts:', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #125 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #125 (line in Coconut source)
    _coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def these(on_this: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_2], on_that: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_2], on_these: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_2], t: These_[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> _coconut_typevar_C_2:  #125 (line in Coconut source)
        """
    these :: (a -> c) -> (b -> c) -> (a -> b -> c) -> These a b -> c
    -- on_these takes two arguments
    """  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(t)  #125 (line in Coconut source)
        if _coconut.isinstance(t, This):  #131 (line in Coconut source)
            _coconut_case_x_14 = t.x  #131 (line in Coconut source)
            return on_this(_coconut_case_x_14)  #131 (line in Coconut source)
        if _coconut.isinstance(t, That):  #132 (line in Coconut source)
            _coconut_case_y_18 = t.y  #132 (line in Coconut source)
            return on_that(_coconut_case_y_18)  #132 (line in Coconut source)
        if _coconut.isinstance(t, These):  #133 (line in Coconut source)
            _coconut_case_x_15 = t.x  #133 (line in Coconut source)
            _coconut_case_y_19 = t.y  #133 (line in Coconut source)
            return on_these(_coconut_case_x_15, _coconut_case_y_19)  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('4 on_this, on_that, on_these, t')  #129 (line in Coconut source)
    def these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """
    these :: (a -> c) -> (b -> c) -> (a -> b -> c) -> These a b -> c
    -- on_these takes two arguments
    """  #125 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_10:  #131 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_this" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                _coconut_match_set_name_on_this = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, This):  #131 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_82, This, 'This', 1)  #131 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_83[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_10 = True  #131 (line in Coconut source)
            if _coconut_match_check_10:  #131 (line in Coconut source)
                on_this = _coconut_match_set_name_on_this  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(on_this)(x)  #131 (line in Coconut source)

        if not _coconut_match_check_10:  #132 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_that" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_on_that = _coconut_match_args[1]  #132 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[3]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, That):  #132 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_84, That, 'That', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_85[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_10 = True  #132 (line in Coconut source)
            if _coconut_match_check_10:  #132 (line in Coconut source)
                on_that = _coconut_match_set_name_on_that  #132 (line in Coconut source)
                y = _coconut_match_set_name_y  #132 (line in Coconut source)

                return _coconut_tail_call_of(on_that)(y)  #132 (line in Coconut source)

        if not _coconut_match_check_10:  #133 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_these" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                _coconut_match_set_name_on_these = _coconut_match_args[2]  #133 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, These):  #133 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, These, 'These', 2)  #133 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_87[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_87[1]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_10 = True  #133 (line in Coconut source)
            if _coconut_match_check_10:  #133 (line in Coconut source)
                on_these = _coconut_match_set_name_on_these  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)
                y = _coconut_match_set_name_y  #133 (line in Coconut source)

                return _coconut_tail_call_of(on_these)(x, y)  #133 (line in Coconut source)



        if _coconut_match_check_10 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def these[A, B, C]:', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def fromThese(default_x: _coconut_typevar_A_3, default_y: _coconut_typevar_B_3, t: These_[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_3]):  #136 (line in Coconut source)
    """
    fromThese :: a -> b -> These a b -> (a, b)
    -- the pair of t's values, with the defaults for any that are missing
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(these)((lambda x: (x, default_y)), (lambda y: (default_x, y)), lambda x, y: (x, y), t)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromThese)  #136 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def mergeTheseWith(f: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_B_4], _coconut_typevar_C_3], combine: _coconut.typing.Callable[[_coconut_typevar_C_3, _coconut_typevar_C_3], _coconut_typevar_C_3], t: These_[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> _coconut_typevar_C_3:  #144 (line in Coconut source)
    """
    mergeTheseWith :: (a -> c) -> (b -> c) -> (c -> c -> c) -> These a b -> c
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(these)(f, g, lambda x, y: combine(f(x), g(y)), t)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeTheseWith)  #144 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def mergeThese(combine: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], t: These_[_coconut_typevar_A_5, _coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #151 (line in Coconut source)
    """
    mergeThese :: (a -> a -> a) -> These a a -> a
    -- the value, or both values combined
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(mergeTheseWith)(ident, ident, combine, t)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeThese)  #151 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #159 (line in Coconut source)

def partitionThese(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_6, _coconut_typevar_B_5]]) -> (_coconut.typing.Tuple[list[_coconut_typevar_A_6], list[_coconut_typevar_B_5], list[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_5])]]):  #159 (line in Coconut source)
    """
    partitionThese :: [These a b] -> ([a], [b], [(a, b)])
    -- the This values, the That values, and the These pairs
    """  #163 (line in Coconut source)
    _coconut_where_items_0 = tuple(ts)  #169 (line in Coconut source)


    return (  #164 (line in Coconut source)
        [t.x for t in _coconut_where_items_0 if (isinstance)(t, This)],  #165 (line in Coconut source)
        [t.y for t in _coconut_where_items_0 if (isinstance)(t, That)],  #166 (line in Coconut source)
        [(t.x, t.y) for t in _coconut_where_items_0 if (isinstance)(t, These)])  #167 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionThese)  #159 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #172 (line in Coconut source)

def partitionHereThere(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_7, _coconut_typevar_B_6]]) -> (_coconut.typing.Tuple[list[_coconut_typevar_A_7], list[_coconut_typevar_B_6]]):  #172 (line in Coconut source)
    """
    partitionHereThere :: [These a b] -> ([a], [b])
    -- every here value, and every there value
    """  #176 (line in Coconut source)
    _coconut_where_items_1 = tuple(ts)  #181 (line in Coconut source)


    return (  #177 (line in Coconut source)
        [t.x for t in _coconut_where_items_1 if not (isinstance)(t, That)],  #178 (line in Coconut source)
        [t.y for t in _coconut_where_items_1 if not (isinstance)(t, This)])  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionHereThere)  #172 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def partitionEithersNE(es: _coconut.typing.Iterable[T.Any]) -> These_[T.Any, T.Any]:  #184 (line in Coconut source)
    """
    partitionEithersNE :: NonEmpty (Either a b) -> These (NonEmpty a) (NonEmpty b)
    -- the Lefts, the Rights, or both, as NonEmpty lists
    """  #188 (line in Coconut source)
    _coconut_where_lefts_0, _coconut_where_rights_0 = partitionEithers(es)  #190 (line in Coconut source)


    return _coconut_tail_call_of(_from_parts)(nonEmpty(_coconut_where_lefts_0), nonEmpty(_coconut_where_rights_0))  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionEithersNE)  #184 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #193 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #193 (line in Coconut source)
    _coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #193 (line in Coconut source)
    def distrThesePair(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_7]), _coconut_typevar_C_4]) -> (_coconut.typing.Tuple[These_[_coconut_typevar_A_8, _coconut_typevar_C_4], These_[_coconut_typevar_B_7, _coconut_typevar_C_4]]):  #193 (line in Coconut source)
        """
    distrThesePair :: These (a, b) c -> (These a c, These b c)
    """  #193 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_11() -> None:  #193 (line in Coconut source)
            if _coconut.isinstance(t, That):  #193 (line in Coconut source)
                pass  #193 (line in Coconut source)
            elif _coconut.isinstance(t, This):  #193 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = t[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #193 (line in Coconut source)
                    pass  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #193 (line in Coconut source)
            elif _coconut.isinstance(t, These):  #193 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = t[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #193 (line in Coconut source)
                    pass  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #193 (line in Coconut source)
            else:  #193 (line in Coconut source)
                _coconut.match_must_be_total(t)  #193 (line in Coconut source)
        if _coconut.isinstance(t, This) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.bool():  #198 (line in Coconut source)
            _coconut_case_a_0 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
            _coconut_case_b_0 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
            return (This(_coconut_case_a_0), This(_coconut_case_b_0))  #198 (line in Coconut source)
        if _coconut.isinstance(t, That):  #199 (line in Coconut source)
            _coconut_case_c_0 = t.y  #199 (line in Coconut source)
            return (That(_coconut_case_c_0), That(_coconut_case_c_0))  #199 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.bool():  #200 (line in Coconut source)
            _coconut_case_a_1 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
            _coconut_case_b_1 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
            _coconut_case_c_1 = t.y  #200 (line in Coconut source)
            return (These(_coconut_case_a_1, _coconut_case_c_1), These(_coconut_case_b_1, _coconut_case_c_1))  #200 (line in Coconut source)


        raise _coconut.NotImplementedError  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    @_coconut_match_params('1 t')  #193 (line in Coconut source)
    def distrThesePair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
        """
    distrThesePair :: These (a, b) c -> (These a c, These b c)
    """  #193 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        if not _coconut_match_check_11:  #198 (line in Coconut source)
            if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, This):  #198 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_88, This, 'This', 1)  #198 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #198 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89[0]  #198 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list) or _coconut.isinstance(_coconut_match_temp_90, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_90) == 2):  #198 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_90[0]  #198 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_90[1]  #198 (line in Coconut source)
                            if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                _coconut_match_check_11 = True  #198 (line in Coconut source)
            if _coconut_match_check_11:  #198 (line in Coconut source)
                a = _coconut_match_set_name_a  #198 (line in Coconut source)
                b = _coconut_match_set_name_b  #198 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_90, _coconut.str_like_types)):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def distrThesePair[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                return (This(a), This(b))  #198 (line in Coconut source)

        if not _coconut_match_check_11:  #199 (line in Coconut source)
            if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, That):  #199 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_data_fields(_coconut_match_temp_91, That, 'That', 1)  #199 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_92[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_11 = True  #199 (line in Coconut source)
            if _coconut_match_check_11:  #199 (line in Coconut source)
                c = _coconut_match_set_name_c  #199 (line in Coconut source)

                return (That(c), That(c))  #199 (line in Coconut source)

        if not _coconut_match_check_11:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, These):  #200 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_data_fields(_coconut_match_temp_93, These, 'These', 2)  #200 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #200 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_temp_94[0]  #200 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_94[1]  #200 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list) or _coconut.isinstance(_coconut_match_temp_95, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_95) == 2):  #200 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_95[0]  #200 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_95[1]  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_11 = True  #200 (line in Coconut source)
            if _coconut_match_check_11:  #200 (line in Coconut source)
                a = _coconut_match_set_name_a  #200 (line in Coconut source)
                b = _coconut_match_set_name_b  #200 (line in Coconut source)
                c = _coconut_match_set_name_c  #200 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_95, _coconut.str_like_types)):  #200 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def distrThesePair[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)

                return (These(a, c), These(b, c))  #200 (line in Coconut source)



        if _coconut_match_check_11 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def distrThesePair[A, B, C]:', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




@_coconut_tco  #203 (line in Coconut source)
def undistrThesePair(pair: (_coconut.typing.Tuple[These_[T.Any, T.Any], These_[T.Any, T.Any]])) -> These_[T.Any, T.Any]:  #203 (line in Coconut source)
    """
    undistrThesePair :: (These a c, These b c) -> These (a, b) c
    -- a pair of heres when both have one, and the first there there is
    """  #207 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_second_0 = pair  #212 (line in Coconut source)


    return _coconut_tail_call_of(_from_parts)(  #208 (line in Coconut source)
        liftA2(lambda a, b: (a, b), justHere(_coconut_where_first_0), justHere(_coconut_where_second_0)),  #209 (line in Coconut source)
        (alt)(justThere(_coconut_where_first_0), justThere(_coconut_where_second_0)))  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(undistrThesePair)  #203 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def distrPairThese(pair: (_coconut.typing.Tuple[These_[T.Any, T.Any], T.Any])) -> These_[T.Any, T.Any]:  #215 (line in Coconut source)
    """
    distrPairThese :: (These a b, c) -> These (a, c) (b, c)
    """  #218 (line in Coconut source)
    _coconut_where_t_0, _coconut_where_c_0 = pair  #220 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_t_0.__bimap__)(lambda a: (a, _coconut_where_c_0), lambda b: (b, _coconut_where_c_0))  #219 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(distrPairThese)  #215 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #223 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #223 (line in Coconut source)
    _coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #223 (line in Coconut source)
    def undistrPairThese(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_C_5]), (_coconut.typing.Tuple[_coconut_typevar_B_8, _coconut_typevar_C_5])]) -> (_coconut.typing.Tuple[These_[_coconut_typevar_A_9, _coconut_typevar_B_8], _coconut_typevar_C_5]):  #223 (line in Coconut source)
        """
    undistrPairThese :: These (a, c) (b, c) -> (These a b, c)
    """  #223 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_12() -> None:  #223 (line in Coconut source)
            if _coconut.isinstance(t, This):  #223 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = t[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #223 (line in Coconut source)
                    pass  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)
            elif _coconut.isinstance(t, That):  #223 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = t[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_3) == 2:  #223 (line in Coconut source)
                    pass  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_3, _coconut_exhaustiveness_field_3 if not _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)
            elif _coconut.isinstance(t, These):  #223 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = t[0]  #223 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = t[1]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 2:  #223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_5) == 2:  #223 (line in Coconut source)
                        pass  #223 (line in Coconut source)
                    else:  #223 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_5, _coconut_exhaustiveness_field_5 if not _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_4, _coconut_exhaustiveness_field_4 if not _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)
            else:  #223 (line in Coconut source)
                _coconut.match_must_be_total(t)  #223 (line in Coconut source)
        if _coconut.isinstance(t, This) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.bool():  #228 (line in Coconut source)
            _coconut_case_a_2 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            _coconut_case_c_2 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            return (This(_coconut_case_a_2), _coconut_case_c_2)  #228 (line in Coconut source)
        if _coconut.isinstance(t, That) and _coconut.isinstance(t.y, _coconut.abc.Sequence) and not _coconut.isinstance(t.y, (_coconut.str, _coconut.bytes)) and _coconut.len(t.y) == 2 and _coconut.bool():  #229 (line in Coconut source)
            _coconut_case_b_2 = t.y[0]  # pyright: ignore[reportGeneralTypeIssues]  #229 (line in Coconut source)
            _coconut_case_c_3 = t.y[1]  # pyright: ignore[reportGeneralTypeIssues]  #229 (line in Coconut source)
            return (That(_coconut_case_b_2), _coconut_case_c_3)  #229 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.isinstance(t.y, _coconut.abc.Sequence) and not _coconut.isinstance(t.y, (_coconut.str, _coconut.bytes)) and _coconut.len(t.y) == 2 and _coconut.bool():  #230 (line in Coconut source)
            _coconut_case_a_3 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
            _coconut_case_c_4 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
            _coconut_case_b_3 = t.y[0]  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
            return (These(_coconut_case_a_3, _coconut_case_b_3), _coconut_case_c_4)  #230 (line in Coconut source)


        raise _coconut.NotImplementedError  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    @_coconut_match_params('1 t')  #223 (line in Coconut source)
    def undistrPairThese(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """
    undistrPairThese :: These (a, c) (b, c) -> (These a b, c)
    """  #223 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        if not _coconut_match_check_12:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, This):  #228 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_data_fields(_coconut_match_temp_96, This, 'This', 1)  #228 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #228 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_temp_97[0]  #228 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list) or _coconut.isinstance(_coconut_match_temp_98, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_98) == 2):  #228 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_98[0]  #228 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_98[1]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_12 = True  #228 (line in Coconut source)
            if _coconut_match_check_12:  #228 (line in Coconut source)
                a = _coconut_match_set_name_a  #228 (line in Coconut source)
                c = _coconut_match_set_name_c  #228 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_98, _coconut.str_like_types)):  #228 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def undistrPairThese[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)

                return (This(a), c)  #228 (line in Coconut source)

        if not _coconut_match_check_12:  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, That):  #229 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_data_fields(_coconut_match_temp_99, That, 'That', 1)  #229 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #229 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_100[0]  #229 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list) or _coconut.isinstance(_coconut_match_temp_101, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_101) == 2):  #229 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_101[0]  #229 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_101[1]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_12 = True  #229 (line in Coconut source)
            if _coconut_match_check_12:  #229 (line in Coconut source)
                b = _coconut_match_set_name_b  #229 (line in Coconut source)
                c = _coconut_match_set_name_c  #229 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_101, _coconut.str_like_types)):  #229 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def undistrPairThese[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)

                return (That(b), c)  #229 (line in Coconut source)

        if not _coconut_match_check_12:  #230 (line in Coconut source)
            if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, These):  #230 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_data_fields(_coconut_match_temp_102, These, 'These', 2)  #230 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #230 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_match_temp_103[0]  #230 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_temp_103[1]  #230 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list) or _coconut.isinstance(_coconut_match_temp_104, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_104) == 2) and ((_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list) or _coconut.isinstance(_coconut_match_temp_105, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_105) == 2):  #230 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_104[0]  #230 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_104[1]  #230 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_105[0]  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_12 = True  #230 (line in Coconut source)
            if _coconut_match_check_12:  #230 (line in Coconut source)
                a = _coconut_match_set_name_a  #230 (line in Coconut source)
                c = _coconut_match_set_name_c  #230 (line in Coconut source)
                b = _coconut_match_set_name_b  #230 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_104, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_105, _coconut.str_like_types)):  #230 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def undistrPairThese[A, B, C]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)

                return (These(a, b), c)  #230 (line in Coconut source)



        if _coconut_match_check_12 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def undistrPairThese[A, B, C]:', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




__all__ = [  #233 (line in Coconut source)
    "These_",  #234 (line in Coconut source)
    "This",  #235 (line in Coconut source)
    "That",  #236 (line in Coconut source)
    "These",  #237 (line in Coconut source)
    "these",  #238 (line in Coconut source)
    "fromThese",  #239 (line in Coconut source)
    "mergeThese",  #240 (line in Coconut source)
    "mergeTheseWith",  #241 (line in Coconut source)
    "partitionThese",  #242 (line in Coconut source)
    "partitionHereThere",  #243 (line in Coconut source)
    "partitionEithersNE",  #244 (line in Coconut source)
    "distrThesePair",  #245 (line in Coconut source)
    "undistrThesePair",  #246 (line in Coconut source)
    "distrPairThese",  #247 (line in Coconut source)
    "undistrPairThese"]  #248 (line in Coconut source)
