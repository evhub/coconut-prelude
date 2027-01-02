#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74a8bedf

# Compiled with Coconut version 3.4.0-post_dev144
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

    more = x => These(["another"], x + 1)
    These(["warning"], 1) `bind` more == These(["warning", "another"], 2)

Data.These.Combinators has the predicates and projections, and
Data.Semialign aligns two structures into one of Theses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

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
                raise _coconut_FunctionMatchError('case def __fmap__[C]', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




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
                raise _coconut_FunctionMatchError('case def __bimap__[C, D]', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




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
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #57 (line in Coconut source)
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
                raise _coconut_FunctionMatchError('case def __bind__', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




    @_coconut_tco  #64 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
        # the heres and the theres combine separately, as Maybes
        return _coconut_tail_call_of(_from_parts)(  #66 (line in Coconut source)
            mappend(justHere(self), justHere(other)),  #67 (line in Coconut source)
            mappend(justThere(self), justThere(other)))  #68 (line in Coconut source)


    if TYPE_CHECKING:  #71 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #71 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #71 (line in Coconut source)
                    pass  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #71 (line in Coconut source)
            if _coconut.isinstance(self, This):  #73 (line in Coconut source)
                return []  #73 (line in Coconut source)
            if _coconut.isinstance(self, That):  #74 (line in Coconut source)
                _coconut_case_y_6 = self.y  #74 (line in Coconut source)
                return [_coconut_case_y_6,]  #74 (line in Coconut source)
            if _coconut.isinstance(self, These):  #75 (line in Coconut source)
                _coconut_case_y_7 = self.y  #75 (line in Coconut source)
                return [_coconut_case_y_7,]  #75 (line in Coconut source)

            raise _coconut.NotImplementedError  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_B_0]'}, classdict=_coconut.locals())  #71 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #71 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #71 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #71 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
            if not _coconut_match_check_3:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, This):  #73 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, This, 'This', 1)  #73 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_3 = True  #73 (line in Coconut source)
                if _coconut_match_check_3:  #73 (line in Coconut source)

                    return []  #73 (line in Coconut source)

            if not _coconut_match_check_3:  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, That):  #74 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, That, 'That', 1)  #74 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #74 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_28[0]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_3 = True  #74 (line in Coconut source)
                if _coconut_match_check_3:  #74 (line in Coconut source)
                    y = _coconut_match_set_name_y  #74 (line in Coconut source)

                    return [y,]  #74 (line in Coconut source)

            if not _coconut_match_check_3:  #75 (line in Coconut source)
                if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #75 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, These):  #75 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, These, 'These', 2)  #75 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #75 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_30[1]  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_3 = True  #75 (line in Coconut source)
                if _coconut_match_check_3:  #75 (line in Coconut source)
                    y = _coconut_match_set_name_y  #75 (line in Coconut source)

                    return [y,]  #75 (line in Coconut source)


            if _coconut_match_check_3 is False:  #71 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




    if TYPE_CHECKING:  #77 (line in Coconut source)
        @_coconut_tco  #77 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #77 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #77 (line in Coconut source)
                    pass  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #77 (line in Coconut source)
            if _coconut.isinstance(self, This):  #79 (line in Coconut source)
                t = self  #79 (line in Coconut source)
                return pure(t)  #79 (line in Coconut source)
            if _coconut.isinstance(self, That):  #80 (line in Coconut source)
                _coconut_case_y_8 = self.y  #80 (line in Coconut source)
                return fmap(That, func(_coconut_case_y_8))  #80 (line in Coconut source)
            if _coconut.isinstance(self, These):  #81 (line in Coconut source)
                x = self.x  #81 (line in Coconut source)
                _coconut_case_y_9 = self.y  #81 (line in Coconut source)
                return fmap(_coconut_partial(These, x), func(_coconut_case_y_9))  #81 (line in Coconut source)

            raise _coconut.NotImplementedError  #77 (line in Coconut source)
    else:  #77 (line in Coconut source)
        @_coconut_tco  #77 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #77 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #77 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #77 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #77 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #77 (line in Coconut source)
            if not _coconut_match_check_4:  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("t" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, This):  #79 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, This, 'This', 1)  #79 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_4 = True  #79 (line in Coconut source)
                if _coconut_match_check_4:  #79 (line in Coconut source)
                    t = _coconut_match_set_name_t  #79 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(t)  #79 (line in Coconut source)

            if not _coconut_match_check_4:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, That):  #80 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, That, 'That', 1)  #80 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_34  #80 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_35[0]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_4 = True  #80 (line in Coconut source)
                if _coconut_match_check_4:  #80 (line in Coconut source)
                    y = _coconut_match_set_name_y  #80 (line in Coconut source)
                    func = _coconut_match_set_name_func  #80 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(That, func(y))  #80 (line in Coconut source)

            if not _coconut_match_check_4:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, These):  #81 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_36, These, 'These', 2)  #81 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_37  #81 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_38[0]  #81 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_38[1]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_4 = True  #81 (line in Coconut source)
                if _coconut_match_check_4:  #81 (line in Coconut source)
                    x = _coconut_match_set_name_x  #81 (line in Coconut source)
                    y = _coconut_match_set_name_y  #81 (line in Coconut source)
                    func = _coconut_match_set_name_func  #81 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(_coconut_partial(These, x), func(y))  #81 (line in Coconut source)


            if _coconut_match_check_4 is False:  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




    if TYPE_CHECKING:  #83 (line in Coconut source)
        def __bitoList__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]) -> T.Tuple[T.Any, ...]:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #83 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #83 (line in Coconut source)
                    pass  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #83 (line in Coconut source)
            if _coconut.isinstance(self, This):  #85 (line in Coconut source)
                _coconut_case_x_6 = self.x  #85 (line in Coconut source)
                return (Left(_coconut_case_x_6),)  #85 (line in Coconut source)
            if _coconut.isinstance(self, That):  #86 (line in Coconut source)
                _coconut_case_y_10 = self.y  #86 (line in Coconut source)
                return (Right(_coconut_case_y_10),)  #86 (line in Coconut source)
            if _coconut.isinstance(self, These):  #87 (line in Coconut source)
                _coconut_case_x_7 = self.x  #87 (line in Coconut source)
                _coconut_case_y_11 = self.y  #87 (line in Coconut source)
                return (Left(_coconut_case_x_7), Right(_coconut_case_y_11))  #87 (line in Coconut source)

            raise _coconut.NotImplementedError  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Tuple[T.Any, ...]'}, classdict=_coconut.locals())  #83 (line in Coconut source)
        def __bitoList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            if not _coconut_match_check_5:  #85 (line in Coconut source)
                if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, This):  #85 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, This, 'This', 1)  #85 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_40[0]  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_5 = True  #85 (line in Coconut source)
                if _coconut_match_check_5:  #85 (line in Coconut source)
                    x = _coconut_match_set_name_x  #85 (line in Coconut source)

                    return (Left(x),)  #85 (line in Coconut source)

            if not _coconut_match_check_5:  #86 (line in Coconut source)
                if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, That):  #86 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, That, 'That', 1)  #86 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_42[0]  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_5 = True  #86 (line in Coconut source)
                if _coconut_match_check_5:  #86 (line in Coconut source)
                    y = _coconut_match_set_name_y  #86 (line in Coconut source)

                    return (Right(y),)  #86 (line in Coconut source)

            if not _coconut_match_check_5:  #87 (line in Coconut source)
                if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, These):  #87 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, These, 'These', 2)  #87 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_44[0]  #87 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_44[1]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_5 = True  #87 (line in Coconut source)
                if _coconut_match_check_5:  #87 (line in Coconut source)
                    x = _coconut_match_set_name_x  #87 (line in Coconut source)
                    y = _coconut_match_set_name_y  #87 (line in Coconut source)

                    return (Left(x), Right(y))  #87 (line in Coconut source)


            if _coconut_match_check_5 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitoList__', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




    if TYPE_CHECKING:  #89 (line in Coconut source)
        @_coconut_tco  #89 (line in Coconut source)
        def __bitraverse__(self: _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], g: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #89 (line in Coconut source)
                if _coconut.isinstance(self, This) or _coconut.isinstance(self, That) or _coconut.isinstance(self, These):  #89 (line in Coconut source)
                    pass  #89 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #89 (line in Coconut source)
            if _coconut.isinstance(self, This):  #91 (line in Coconut source)
                _coconut_case_x_8 = self.x  #91 (line in Coconut source)
                return fmap(This, f(_coconut_case_x_8))  #91 (line in Coconut source)
            if _coconut.isinstance(self, That):  #92 (line in Coconut source)
                _coconut_case_y_12 = self.y  #92 (line in Coconut source)
                return fmap(That, g(_coconut_case_y_12))  #92 (line in Coconut source)
            if _coconut.isinstance(self, These):  #93 (line in Coconut source)
                _coconut_case_x_9 = self.x  #93 (line in Coconut source)
                _coconut_case_y_13 = self.y  #93 (line in Coconut source)
                return liftA2(These, f(_coconut_case_x_9), g(_coconut_case_y_13))  #93 (line in Coconut source)


            raise _coconut.NotImplementedError  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        @_coconut_tco  #89 (line in Coconut source)
        @_coconut_match_params('1 self, f, g', {"f": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "g": '_coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #89 (line in Coconut source)
        def __bitraverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #89 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #89 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #89 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
            if not _coconut_match_check_6:  #91 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, This):  #91 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, This, 'This', 1)  #91 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_46[0]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_6 = True  #91 (line in Coconut source)
                if _coconut_match_check_6:  #91 (line in Coconut source)
                    x = _coconut_match_set_name_x  #91 (line in Coconut source)
                    f = _coconut_match_set_name_f  #91 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(This, f(x))  #91 (line in Coconut source)

            if not _coconut_match_check_6:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, That):  #92 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_47, That, 'That', 1)  #92 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_48  #92 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_49[0]  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_6 = True  #92 (line in Coconut source)
                if _coconut_match_check_6:  #92 (line in Coconut source)
                    y = _coconut_match_set_name_y  #92 (line in Coconut source)
                    g = _coconut_match_set_name_g  #92 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(That, g(y))  #92 (line in Coconut source)

            if not _coconut_match_check_6:  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #93 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, These):  #93 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_50, These, 'These', 2)  #93 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_51  #93 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_52  #93 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #93 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_53[0]  #93 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_53[1]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_6 = True  #93 (line in Coconut source)
                if _coconut_match_check_6:  #93 (line in Coconut source)
                    x = _coconut_match_set_name_x  #93 (line in Coconut source)
                    y = _coconut_match_set_name_y  #93 (line in Coconut source)
                    f = _coconut_match_set_name_f  #93 (line in Coconut source)
                    g = _coconut_match_set_name_g  #93 (line in Coconut source)

                    return _coconut_tail_call_of(liftA2)(These, f(x), g(y))  #93 (line in Coconut source)



            if _coconut_match_check_6 is False:  #89 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitraverse__', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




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
    class _coconut_data_fields_This(_coconut.NamedTuple("This", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #37 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        x: _coconut_typevar_A_0  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #37 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #37 (line in Coconut source)
        __iter_getitem__ = None  #37 (line in Coconut source)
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
    class _coconut_data_fields_That(_coconut.NamedTuple("That", [("y", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        y: _coconut_typevar_B_0  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (y,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #38 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #38 (line in Coconut source)
        __iter_getitem__ = None  #38 (line in Coconut source)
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
    class _coconut_data_fields_These(_coconut.NamedTuple("These", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        x: _coconut_typevar_A_0  #39 (line in Coconut source)
        y: _coconut_typevar_B_0  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #39 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    These_: _coconut.typing.TypeAlias = _coconut.typing.Union[This[_coconut_typevar_A_0, _coconut_typevar_B_0], That[_coconut_typevar_A_0, _coconut_typevar_B_0], These[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_These_.__union_variants__ = (This, That, These)  #30 (line in Coconut source)
    _coconut_union_These_.__union__ = _coconut_union_These_  #30 (line in Coconut source)
    These_ = _coconut_union_These_  #30 (line in Coconut source)

if TYPE_CHECKING:  #96 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def justHere(t: These_[_coconut_typevar_A_1, T.Any]) -> Maybe[_coconut_typevar_A_1]:  #96 (line in Coconut source)
        """
    justHere :: These a b -> Maybe a
    -- the here value of a This or a These (from Data.These.Combinators)
    """  #96 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #96 (line in Coconut source)
            if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #96 (line in Coconut source)
                pass  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(t)  #96 (line in Coconut source)
        if _coconut.isinstance(t, This):  #102 (line in Coconut source)
            _coconut_case_x_10 = t.x  #102 (line in Coconut source)
            return Just(_coconut_case_x_10)  #102 (line in Coconut source)
        if _coconut.isinstance(t, That):  #103 (line in Coconut source)
            return Nothing()  #103 (line in Coconut source)
        if _coconut.isinstance(t, These):  #104 (line in Coconut source)
            _coconut_case_x_11 = t.x  #104 (line in Coconut source)
            return Just(_coconut_case_x_11)  #104 (line in Coconut source)


        raise _coconut.NotImplementedError  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('1 t')  #96 (line in Coconut source)
    def justHere(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """
    justHere :: These a b -> Maybe a
    -- the here value of a This or a These (from Data.These.Combinators)
    """  #96 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_7:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, This):  #102 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, This, 'This', 1)  #102 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_7 = True  #102 (line in Coconut source)
            if _coconut_match_check_7:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #102 (line in Coconut source)

        if not _coconut_match_check_7:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, That):  #103 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, That, 'That', 1)  #103 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_7 = True  #103 (line in Coconut source)
            if _coconut_match_check_7:  #103 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #103 (line in Coconut source)

        if not _coconut_match_check_7:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, These):  #104 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, These, 'These', 2)  #104 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_7 = True  #104 (line in Coconut source)
            if _coconut_match_check_7:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #104 (line in Coconut source)



        if _coconut_match_check_7 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justHere[A]', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




if TYPE_CHECKING:  #107 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def justThere(t: These_[T.Any, _coconut_typevar_B_1]) -> Maybe[_coconut_typevar_B_1]:  #107 (line in Coconut source)
        """
    justThere :: These a b -> Maybe b
    -- the there value of a That or a These (from Data.These.Combinators)
    """  #107 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #107 (line in Coconut source)
            if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #107 (line in Coconut source)
                pass  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _coconut.match_must_be_total(t)  #107 (line in Coconut source)
        if _coconut.isinstance(t, This):  #113 (line in Coconut source)
            return Nothing()  #113 (line in Coconut source)
        if _coconut.isinstance(t, That):  #114 (line in Coconut source)
            _coconut_case_y_14 = t.y  #114 (line in Coconut source)
            return Just(_coconut_case_y_14)  #114 (line in Coconut source)
        if _coconut.isinstance(t, These):  #115 (line in Coconut source)
            _coconut_case_y_15 = t.y  #115 (line in Coconut source)
            return Just(_coconut_case_y_15)  #115 (line in Coconut source)


        raise _coconut.NotImplementedError  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('1 t')  #107 (line in Coconut source)
    def justThere(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    justThere :: These a b -> Maybe b
    -- the there value of a That or a These (from Data.These.Combinators)
    """  #107 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_8:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, This):  #113 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, This, 'This', 1)  #113 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_8 = True  #113 (line in Coconut source)
            if _coconut_match_check_8:  #113 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #113 (line in Coconut source)

        if not _coconut_match_check_8:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, That):  #114 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, That, 'That', 1)  #114 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_63[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_8 = True  #114 (line in Coconut source)
            if _coconut_match_check_8:  #114 (line in Coconut source)
                y = _coconut_match_set_name_y  #114 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y)  #114 (line in Coconut source)

        if not _coconut_match_check_8:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, These):  #115 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_64, These, 'These', 2)  #115 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_65[1]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_8 = True  #115 (line in Coconut source)
            if _coconut_match_check_8:  #115 (line in Coconut source)
                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y)  #115 (line in Coconut source)



        if _coconut_match_check_8 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThere[B]', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




if TYPE_CHECKING:  #118 (line in Coconut source)
    def _from_parts(here: Maybe[T.Any], there: Maybe[T.Any]) -> T.Any:  #118 (line in Coconut source)
        """The These with here and there values from two Maybes, not both Nothing."""  #118 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #118 (line in Coconut source)
            if _coconut.isinstance(here, _coconut.unhandled_data_type(Just, 1)[0] or Just) and _coconut.isinstance(here, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #118 (line in Coconut source)
                pass  #118 (line in Coconut source)
            elif _coconut.isinstance(here, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #118 (line in Coconut source)
                _coconut.match_unhandled(here)  #118 (line in Coconut source)
                if _coconut.isinstance(there, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(there, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #118 (line in Coconut source)
                    pass  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut.match_must_be_total(there)  #118 (line in Coconut source)
            elif _coconut.isinstance(here, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #118 (line in Coconut source)
                _coconut.match_unhandled(here)  #118 (line in Coconut source)
                if _coconut.isinstance(there, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(there, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #118 (line in Coconut source)
                    pass  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut.match_must_be_total(there)  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(here)  #118 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_item_0 = here  #121 (line in Coconut source)
        _coconut_case_item_1 = there  #121 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.bool():  #121 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #121 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #121 (line in Coconut source)
            _coconut_case_x_12 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #121 (line in Coconut source)
            return This(_coconut_case_x_12)  #121 (line in Coconut source)
        _coconut_case_item_2 = here  #122 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        _coconut_case_item_3 = there  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Just)  #122 (line in Coconut source)
            _coconut_case_y_16 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_3))[0]  #122 (line in Coconut source)
            return That(_coconut_case_y_16)  #122 (line in Coconut source)
        _coconut_case_item_4 = here  #123 (line in Coconut source)
        _coconut_case_item_5 = there  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Just)  #123 (line in Coconut source)
            _coconut_case_x_13 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #123 (line in Coconut source)
            _coconut_case_y_17 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_5))[0]  #123 (line in Coconut source)
            return These(_coconut_case_x_13, _coconut_case_y_17)  #123 (line in Coconut source)
        _coconut_case_item_6 = here  #124 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        _coconut_case_item_7 = there  #124 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_2)  #124 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_3)  #124 (line in Coconut source)
            raise ValueError("a These needs a here value, a there value, or both")  #125 (line in Coconut source)


        raise _coconut.NotImplementedError  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_match_params('2 here, there', {"here": 'Maybe[T.Any]', "there": 'Maybe[T.Any]', "return": 'T.Any'})  #118 (line in Coconut source)
    def _from_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """The These with here and there values from two Maybes, not both Nothing."""  #118 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_temp_66 = _coconut_match_temp_67 = _coconut_match_temp_68 = _coconut_match_temp_69 = _coconut_sentinel  #118 (line in Coconut source)
        if not _coconut_match_check_9:  #121 (line in Coconut source)
            if not TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #121 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[1]  #121 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_70, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_71, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #121 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_70, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_71, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        if (_coconut_match_temp_66 is not None) and (_coconut_match_temp_69 is not None):  #121 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_66[0]  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_9 = True  #121 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #121 (line in Coconut source)
                            _coconut_match_check_9 = None  #121 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_70, Just, 'Just', 1, ())  #121 (line in Coconut source)
                if _coconut_match_check_9:  #121 (line in Coconut source)
                    x = _coconut_match_set_name_x  #121 (line in Coconut source)

                    return This(x)  #121 (line in Coconut source)

        if not _coconut_match_check_9:  #122 (line in Coconut source)
            if not TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) if _coconut_match_args_len == 2 else False  #122 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #122 (line in Coconut source)
                if _coconut_match_args_len == 2:  #122 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0]  #122 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[1]  #122 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_72, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and (_coconut.isinstance(_coconut_match_temp_73, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #122 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_72, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                        if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_67 is not None):  #122 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_67[0]  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_9 = True  #122 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_68 is None:  #122 (line in Coconut source)
                            _coconut_match_check_9 = None  #122 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_72, Nothing, 'Nothing', 0, ())  #122 (line in Coconut source)
                if _coconut_match_check_9:  #122 (line in Coconut source)
                    y = _coconut_match_set_name_y  #122 (line in Coconut source)

                    return That(y)  #122 (line in Coconut source)

        if not _coconut_match_check_9:  #123 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #123 (line in Coconut source)
                if _coconut_match_args_len == 2:  #123 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0]  #123 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[1]  #123 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_74, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and ((not TYPE_CHECKING and _coconut_match_temp_67 is _coconut_match_temp_75 or _coconut.isinstance(_coconut_match_temp_75, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #123 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_74, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_66 is not _coconut_match_temp_74 else _coconut_match_temp_74  # type: _coconut_matched_fields  #123 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_75, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_67 is not _coconut_match_temp_75 else _coconut_match_temp_75  # type: _coconut_matched_fields  #123 (line in Coconut source)
                        if (_coconut_match_temp_76 is not None) and (_coconut_match_temp_77 is not None):  #123 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_76[0]  #123 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_77[0]  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_9 = True  #123 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #123 (line in Coconut source)
                            _coconut_match_check_9 = None  #123 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_74, Just, 'Just', 1, ())  #123 (line in Coconut source)
                if _coconut_match_check_9:  #123 (line in Coconut source)
                    x = _coconut_match_set_name_x  #123 (line in Coconut source)
                    y = _coconut_match_set_name_y  #123 (line in Coconut source)

                    return These(x, y)  #123 (line in Coconut source)

        if not _coconut_match_check_9:  #124 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #124 (line in Coconut source)
                if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[0]  #124 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[1]  #124 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_78, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and ((not TYPE_CHECKING and _coconut_match_temp_69 is _coconut_match_temp_79 or _coconut.isinstance(_coconut_match_temp_79, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))):  #124 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_78, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_68 is not _coconut_match_temp_78 else _coconut_match_temp_78  # type: _coconut_matched_fields  #124 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_69 is not _coconut_match_temp_79 else _coconut_match_temp_79  # type: _coconut_matched_fields  #124 (line in Coconut source)
                        if (_coconut_match_temp_80 is not None) and (_coconut_match_temp_81 is not None):  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_9 = True  #124 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #124 (line in Coconut source)
                            _coconut_match_check_9 = None  #124 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_78, Nothing, 'Nothing', 0, ())  #124 (line in Coconut source)
                if _coconut_match_check_9:  #124 (line in Coconut source)

                    raise ValueError("a These needs a here value, a there value, or both")  #125 (line in Coconut source)



        if not _coconut_match_check_9:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_parts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_0)  #118 (line in Coconut source)




if TYPE_CHECKING:  #128 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #128 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #128 (line in Coconut source)
    _coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def these(on_this: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_2], on_that: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_2], on_these: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_2], t: These_[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> _coconut_typevar_C_2:  #128 (line in Coconut source)
        """
    these :: (a -> c) -> (b -> c) -> (a -> b -> c) -> These a b -> c
    -- on_these takes two arguments
    """  #128 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #128 (line in Coconut source)
            if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(t)  #128 (line in Coconut source)
        if _coconut.isinstance(t, This):  #134 (line in Coconut source)
            _coconut_case_x_14 = t.x  #134 (line in Coconut source)
            return on_this(_coconut_case_x_14)  #134 (line in Coconut source)
        if _coconut.isinstance(t, That):  #135 (line in Coconut source)
            _coconut_case_y_18 = t.y  #135 (line in Coconut source)
            return on_that(_coconut_case_y_18)  #135 (line in Coconut source)
        if _coconut.isinstance(t, These):  #136 (line in Coconut source)
            _coconut_case_x_15 = t.x  #136 (line in Coconut source)
            _coconut_case_y_19 = t.y  #136 (line in Coconut source)
            return on_these(_coconut_case_x_15, _coconut_case_y_19)  #136 (line in Coconut source)


        raise _coconut.NotImplementedError  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('4 on_this, on_that, on_these, t')  #128 (line in Coconut source)
    def these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    these :: (a -> c) -> (b -> c) -> (a -> b -> c) -> These a b -> c
    -- on_these takes two arguments
    """  #128 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if not _coconut_match_check_10:  #134 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_this" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                _coconut_match_set_name_on_this = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, This):  #134 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_82, This, 'This', 1)  #134 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_83[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_10 = True  #134 (line in Coconut source)
            if _coconut_match_check_10:  #134 (line in Coconut source)
                on_this = _coconut_match_set_name_on_this  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)

                return _coconut_tail_call_of(on_this)(x)  #134 (line in Coconut source)

        if not _coconut_match_check_10:  #135 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_that" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                _coconut_match_set_name_on_that = _coconut_match_args[1]  #135 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[3]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, That):  #135 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_84, That, 'That', 1)  #135 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_85[0]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_10 = True  #135 (line in Coconut source)
            if _coconut_match_check_10:  #135 (line in Coconut source)
                on_that = _coconut_match_set_name_on_that  #135 (line in Coconut source)
                y = _coconut_match_set_name_y  #135 (line in Coconut source)

                return _coconut_tail_call_of(on_that)(y)  #135 (line in Coconut source)

        if not _coconut_match_check_10:  #136 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_these" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_on_these = _coconut_match_args[2]  #136 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, These):  #136 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, These, 'These', 2)  #136 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_87[0]  #136 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_87[1]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_10 = True  #136 (line in Coconut source)
            if _coconut_match_check_10:  #136 (line in Coconut source)
                on_these = _coconut_match_set_name_on_these  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)
                y = _coconut_match_set_name_y  #136 (line in Coconut source)

                return _coconut_tail_call_of(on_these)(x, y)  #136 (line in Coconut source)



        if _coconut_match_check_10 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def these[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def fromThese(default_x: _coconut_typevar_A_3, default_y: _coconut_typevar_B_3, t: These_[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_3]):  #139 (line in Coconut source)
    """
    fromThese :: a -> b -> These a b -> (a, b)
    -- the pair of t's values, with the defaults for any that are missing
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(these)((lambda x: (x, default_y)), (lambda y: (default_x, y)), lambda x, y: (x, y), t)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromThese)  #139 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def mergeTheseWith(  #147 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_C_3],  #148 (line in Coconut source)
    g: _coconut.typing.Callable[[_coconut_typevar_B_4], _coconut_typevar_C_3],  #149 (line in Coconut source)
    combine: _coconut.typing.Callable[[_coconut_typevar_C_3, _coconut_typevar_C_3], _coconut_typevar_C_3],  #150 (line in Coconut source)
    t: These_[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> _coconut_typevar_C_3:  #151 (line in Coconut source)
    """
    mergeTheseWith :: (a -> c) -> (b -> c) -> (c -> c -> c) -> These a b -> c
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(these)(f, g, lambda x, y: combine(f(x), g(y)), t)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeTheseWith)  #147 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def mergeThese(combine: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], t: These_[_coconut_typevar_A_5, _coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #159 (line in Coconut source)
    """
    mergeThese :: (a -> a -> a) -> These a a -> a
    -- the value, or both values combined
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(mergeTheseWith)(ident, ident, combine, t)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeThese)  #159 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #167 (line in Coconut source)

def partitionThese(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_6, _coconut_typevar_B_5]]) -> (_coconut.typing.Tuple[list[_coconut_typevar_A_6], list[_coconut_typevar_B_5], list[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_5])]]):  #167 (line in Coconut source)
    """
    partitionThese :: [These a b] -> ([a], [b], [(a, b)])
    -- the This values, the That values, and the These pairs
    """  #171 (line in Coconut source)
    _coconut_where_items_0 = tuple(ts)  #177 (line in Coconut source)


    return (  #172 (line in Coconut source)
        [t.x for t in _coconut_where_items_0 if (_coconut.isinstance)(t, This)],  #173 (line in Coconut source)
        [t.y for t in _coconut_where_items_0 if (_coconut.isinstance)(t, That)],  #174 (line in Coconut source)
        [(t.x, t.y) for t in _coconut_where_items_0 if (_coconut.isinstance)(t, These)])  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionThese)  #167 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #180 (line in Coconut source)

def partitionHereThere(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_7, _coconut_typevar_B_6]]) -> (_coconut.typing.Tuple[list[_coconut_typevar_A_7], list[_coconut_typevar_B_6]]):  #180 (line in Coconut source)
    """
    partitionHereThere :: [These a b] -> ([a], [b])
    -- every here value, and every there value
    """  #184 (line in Coconut source)
    _coconut_where_items_1 = tuple(ts)  #189 (line in Coconut source)


    return (  #185 (line in Coconut source)
        [t.x for t in _coconut_where_items_1 if not (_coconut.isinstance)(t, That)],  #186 (line in Coconut source)
        [t.y for t in _coconut_where_items_1 if not (_coconut.isinstance)(t, This)])  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionHereThere)  #180 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def partitionEithersNE(es: _coconut.typing.Iterable[T.Any]) -> These_[T.Any, T.Any]:  #192 (line in Coconut source)
    """
    partitionEithersNE :: NonEmpty (Either a b) -> These (NonEmpty a) (NonEmpty b)
    -- the Lefts, the Rights, or both, as NonEmpty lists
    """  #196 (line in Coconut source)
    _coconut_where_lefts_0, _coconut_where_rights_0 = partitionEithers(es)  #198 (line in Coconut source)


    return _coconut_tail_call_of(_from_parts)(nonEmpty(_coconut_where_lefts_0), nonEmpty(_coconut_where_rights_0))  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionEithersNE)  #192 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #201 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #201 (line in Coconut source)
    _coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #201 (line in Coconut source)
    def distrThesePair(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_7]), _coconut_typevar_C_4]) -> (_coconut.typing.Tuple[These_[_coconut_typevar_A_8, _coconut_typevar_C_4], These_[_coconut_typevar_B_7, _coconut_typevar_C_4]]):  #201 (line in Coconut source)
        """
    distrThesePair :: These (a, b) c -> (These a c, These b c)
    """  #201 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_11() -> None:  #201 (line in Coconut source)
            if _coconut.isinstance(t, That):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            elif _coconut.isinstance(t, This):  #201 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = t[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #201 (line in Coconut source)
                    pass  #201 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #201 (line in Coconut source)
            elif _coconut.isinstance(t, These):  #201 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = t[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #201 (line in Coconut source)
                    pass  #201 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(t)  #201 (line in Coconut source)
        if _coconut.isinstance(t, This) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.bool():  #206 (line in Coconut source)
            _coconut_case_a_0 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            _coconut_case_b_0 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            return (This(_coconut_case_a_0), This(_coconut_case_b_0))  #206 (line in Coconut source)
        if _coconut.isinstance(t, That):  #207 (line in Coconut source)
            _coconut_case_c_0 = t.y  #207 (line in Coconut source)
            return (That(_coconut_case_c_0), That(_coconut_case_c_0))  #207 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.bool():  #208 (line in Coconut source)
            _coconut_case_a_1 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #208 (line in Coconut source)
            _coconut_case_b_1 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #208 (line in Coconut source)
            _coconut_case_c_1 = t.y  #208 (line in Coconut source)
            return (These(_coconut_case_a_1, _coconut_case_c_1), These(_coconut_case_b_1, _coconut_case_c_1))  #208 (line in Coconut source)


        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_match_params('1 t')  #201 (line in Coconut source)
    def distrThesePair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """
    distrThesePair :: These (a, b) c -> (These a c, These b c)
    """  #201 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_11:  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, This):  #206 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_88, This, 'This', 1)  #206 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #206 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89[0]  #206 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list) or _coconut.isinstance(_coconut_match_temp_90, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_90, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_90) == 2):  #206 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_90[0]  #206 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_90[1]  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_11 = True  #206 (line in Coconut source)
            if _coconut_match_check_11:  #206 (line in Coconut source)
                a = _coconut_match_set_name_a  #206 (line in Coconut source)
                b = _coconut_match_set_name_b  #206 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_90, _coconut.str_like_types)):  #206 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(This((a, b)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)

                return (This(a), This(b))  #206 (line in Coconut source)

        if not _coconut_match_check_11:  #207 (line in Coconut source)
            if _coconut_match_args_len == 1:  #207 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, That):  #207 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_data_fields(_coconut_match_temp_91, That, 'That', 1)  #207 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_92[0]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_11 = True  #207 (line in Coconut source)
            if _coconut_match_check_11:  #207 (line in Coconut source)
                c = _coconut_match_set_name_c  #207 (line in Coconut source)

                return (That(c), That(c))  #207 (line in Coconut source)

        if not _coconut_match_check_11:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, These):  #208 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_data_fields(_coconut_match_temp_93, These, 'These', 2)  #208 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #208 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_temp_94[0]  #208 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_94[1]  #208 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list) or _coconut.isinstance(_coconut_match_temp_95, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_95, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_95) == 2):  #208 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_95[0]  #208 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_95[1]  #208 (line in Coconut source)
                            if not _coconut_match_kwargs:  #208 (line in Coconut source)
                                _coconut_match_check_11 = True  #208 (line in Coconut source)
            if _coconut_match_check_11:  #208 (line in Coconut source)
                a = _coconut_match_set_name_a  #208 (line in Coconut source)
                b = _coconut_match_set_name_b  #208 (line in Coconut source)
                c = _coconut_match_set_name_c  #208 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_95, _coconut.str_like_types)):  #208 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(These((a, b), c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)

                return (These(a, c), These(b, c))  #208 (line in Coconut source)



        if _coconut_match_check_11 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def distrThesePair[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




@_coconut_tco  #211 (line in Coconut source)
def undistrThesePair(  #211 (line in Coconut source)
    pair: (_coconut.typing.Tuple[These_[T.Any, T.Any], These_[T.Any, T.Any]])  #212 (line in Coconut source)
    ) -> These_[T.Any, T.Any]:  #213 (line in Coconut source)
    """
    undistrThesePair :: (These a c, These b c) -> These (a, b) c
    -- a pair of heres when both have one, and the first there there is
    """  #217 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_second_0 = pair  #222 (line in Coconut source)


    return _coconut_tail_call_of(_from_parts)(  #218 (line in Coconut source)
        liftA2(lambda a, b: (a, b), justHere(_coconut_where_first_0), justHere(_coconut_where_second_0)),  #219 (line in Coconut source)
        (alt)(justThere(_coconut_where_first_0), justThere(_coconut_where_second_0)))  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(undistrThesePair)  #211 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def distrPairThese(pair: (_coconut.typing.Tuple[These_[T.Any, T.Any], T.Any])) -> These_[T.Any, T.Any]:  #225 (line in Coconut source)
    """
    distrPairThese :: (These a b, c) -> These (a, c) (b, c)
    """  #228 (line in Coconut source)
    _coconut_where_t_0, _coconut_where_c_0 = pair  #230 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_t_0.__bimap__)(lambda a: (a, _coconut_where_c_0), lambda b: (b, _coconut_where_c_0))  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(distrPairThese)  #225 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #233 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #233 (line in Coconut source)
    _coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #233 (line in Coconut source)
    def undistrPairThese(t: These_[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_C_5]), (_coconut.typing.Tuple[_coconut_typevar_B_8, _coconut_typevar_C_5])]) -> (_coconut.typing.Tuple[These_[_coconut_typevar_A_9, _coconut_typevar_B_8], _coconut_typevar_C_5]):  #233 (line in Coconut source)
        """
    undistrPairThese :: These (a, c) (b, c) -> (These a b, c)
    """  #233 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_12() -> None:  #233 (line in Coconut source)
            if _coconut.isinstance(t, This):  #233 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = t[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #233 (line in Coconut source)
                    pass  #233 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #233 (line in Coconut source)
            elif _coconut.isinstance(t, That):  #233 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = t[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_3) == 2:  #233 (line in Coconut source)
                    pass  #233 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_3, _coconut_exhaustiveness_field_3 if not _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #233 (line in Coconut source)
            elif _coconut.isinstance(t, These):  #233 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = t[0]  #233 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = t[1]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 2:  #233 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_5) == 2:  #233 (line in Coconut source)
                        pass  #233 (line in Coconut source)
                    else:  #233 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_5, _coconut_exhaustiveness_field_5 if not _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #233 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_4, _coconut_exhaustiveness_field_4 if not _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(t)  #233 (line in Coconut source)
        if _coconut.isinstance(t, This) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.bool():  #238 (line in Coconut source)
            _coconut_case_a_2 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            _coconut_case_c_2 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            return (This(_coconut_case_a_2), _coconut_case_c_2)  #238 (line in Coconut source)
        if _coconut.isinstance(t, That) and _coconut.isinstance(t.y, _coconut.abc.Sequence) and not _coconut.isinstance(t.y, (_coconut.str, _coconut.bytes)) and _coconut.len(t.y) == 2 and _coconut.bool():  #239 (line in Coconut source)
            _coconut_case_b_2 = t.y[0]  # pyright: ignore[reportGeneralTypeIssues]  #239 (line in Coconut source)
            _coconut_case_c_3 = t.y[1]  # pyright: ignore[reportGeneralTypeIssues]  #239 (line in Coconut source)
            return (That(_coconut_case_b_2), _coconut_case_c_3)  #239 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.isinstance(t.x, _coconut.abc.Sequence) and not _coconut.isinstance(t.x, (_coconut.str, _coconut.bytes)) and _coconut.len(t.x) == 2 and _coconut.isinstance(t.y, _coconut.abc.Sequence) and not _coconut.isinstance(t.y, (_coconut.str, _coconut.bytes)) and _coconut.len(t.y) == 2 and _coconut.bool():  #240 (line in Coconut source)
            _coconut_case_a_3 = t.x[0]  # pyright: ignore[reportGeneralTypeIssues]  #240 (line in Coconut source)
            _coconut_case_c_4 = t.x[1]  # pyright: ignore[reportGeneralTypeIssues]  #240 (line in Coconut source)
            _coconut_case_b_3 = t.y[0]  # pyright: ignore[reportGeneralTypeIssues]  #240 (line in Coconut source)
            return (These(_coconut_case_a_3, _coconut_case_b_3), _coconut_case_c_4)  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_match_params('1 t')  #233 (line in Coconut source)
    def undistrPairThese(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
        """
    undistrPairThese :: These (a, c) (b, c) -> (These a b, c)
    """  #233 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        if not _coconut_match_check_12:  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, This):  #238 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_data_fields(_coconut_match_temp_96, This, 'This', 1)  #238 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #238 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_temp_97[0]  #238 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list) or _coconut.isinstance(_coconut_match_temp_98, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_98, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_98) == 2):  #238 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_98[0]  #238 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_98[1]  #238 (line in Coconut source)
                            if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                _coconut_match_check_12 = True  #238 (line in Coconut source)
            if _coconut_match_check_12:  #238 (line in Coconut source)
                a = _coconut_match_set_name_a  #238 (line in Coconut source)
                c = _coconut_match_set_name_c  #238 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_98, _coconut.str_like_types)):  #238 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(This((a, c)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)

                return (This(a), c)  #238 (line in Coconut source)

        if not _coconut_match_check_12:  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, That):  #239 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_data_fields(_coconut_match_temp_99, That, 'That', 1)  #239 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #239 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_100[0]  #239 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list) or _coconut.isinstance(_coconut_match_temp_101, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_101, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_101) == 2):  #239 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_101[0]  #239 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_101[1]  #239 (line in Coconut source)
                            if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                _coconut_match_check_12 = True  #239 (line in Coconut source)
            if _coconut_match_check_12:  #239 (line in Coconut source)
                b = _coconut_match_set_name_b  #239 (line in Coconut source)
                c = _coconut_match_set_name_c  #239 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_101, _coconut.str_like_types)):  #239 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(That((b, c)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)

                return (That(b), c)  #239 (line in Coconut source)

        if not _coconut_match_check_12:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, These):  #240 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_data_fields(_coconut_match_temp_102, These, 'These', 2)  #240 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #240 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_match_temp_103[0]  #240 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_temp_103[1]  #240 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list) or _coconut.isinstance(_coconut_match_temp_104, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_104, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_104) == 2) and ((_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list) or _coconut.isinstance(_coconut_match_temp_105, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_105, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_105) == 2):  #240 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_104[0]  #240 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_104[1]  #240 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_105[0]  #240 (line in Coconut source)
                            if not _coconut_match_kwargs:  #240 (line in Coconut source)
                                _coconut_match_check_12 = True  #240 (line in Coconut source)
            if _coconut_match_check_12:  #240 (line in Coconut source)
                a = _coconut_match_set_name_a  #240 (line in Coconut source)
                c = _coconut_match_set_name_c  #240 (line in Coconut source)
                b = _coconut_match_set_name_b  #240 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_104, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_105, _coconut.str_like_types)):  #240 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(These((a, c), (b, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #240 (line in Coconut source)

                return (These(a, b), c)  #240 (line in Coconut source)



        if _coconut_match_check_12 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def undistrPairThese[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




__all__ = [  #243 (line in Coconut source)
    "These_",  #244 (line in Coconut source)
    "This",  #245 (line in Coconut source)
    "That",  #246 (line in Coconut source)
    "These",  #247 (line in Coconut source)
    "these",  #248 (line in Coconut source)
    "fromThese",  #249 (line in Coconut source)
    "mergeThese",  #250 (line in Coconut source)
    "mergeTheseWith",  #251 (line in Coconut source)
    "partitionThese",  #252 (line in Coconut source)
    "partitionHereThere",  #253 (line in Coconut source)
    "partitionEithersNE",  #254 (line in Coconut source)
    "distrThesePair",  #255 (line in Coconut source)
    "undistrThesePair",  #256 (line in Coconut source)
    "distrPairThese",  #257 (line in Coconut source)
    "undistrPairThese"]  #258 (line in Coconut source)
