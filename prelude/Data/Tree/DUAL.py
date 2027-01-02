#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17baa123

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Tree/DUAL.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Tree.DUAL (the dual-tree package): trees with values at their leaves,
and two kinds of annotations from monoids. The ones that go up summarize
everything below, and the ones that go down act on everything below,
including what's gone up from there.

    t = applyD(Endo((x => Sum(x.getSum * 2))), leaf(Sum(1), "a") <> leaf(Sum(2), "b")) <> leaf(Sum(10), "c")
    getU(t) == Just(Sum(16))

A tree is a Monoid, whose <> puts trees next to each other. Trees that were
made by joining others aren't nested, so that it's associative.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.Monoid.Action import act  #18 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_DUALTree: 'DUALTree[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #21 (line in Coconut source)
class _coconut_union_DUALTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #21 (line in Coconut source)
    """
    data DUALTree d u a l
    -- with annotations that go down, that go up, and that stay where they are,
    --  and what's at the leaves
    """  #26 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_DUALTree[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DUALTree[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('_Empty', '_LeafU', '_Leaf', '_Concat', '_Act', '_Annot')  #21 (line in Coconut source)

    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[_Empty[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]], other: DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]) -> DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            if _coconut.isinstance(self, _Empty):  #36 (line in Coconut source)
                return other  #36 (line in Coconut source)
            if _coconut.isinstance(other, _Empty):  #37 (line in Coconut source)
                return self  #37 (line in Coconut source)
            return _Concat(  #38 (line in Coconut source)
                mappend(self.up, other.up), _side_by_side(self) + _side_by_side(other))  #39 (line in Coconut source)

    else:  #34 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]', "return": 'DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]'}, classdict=_coconut.locals())  #34 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _Empty):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Empty and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _Empty, '_Empty', 0)  #36 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    other = _coconut_match_set_name_other  #36 (line in Coconut source)

                    return other  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #37 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, _Empty):  #37 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Empty and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, _Empty, '_Empty', 0)  #37 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    self = _coconut_match_set_name_self  #37 (line in Coconut source)

                    return self  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #38 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #38 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_5  #38 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_6  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    self = _coconut_match_set_name_self  #38 (line in Coconut source)
                    other = _coconut_match_set_name_other  #38 (line in Coconut source)

                    return _Concat(  #38 (line in Coconut source)
                        mappend(self.up, other.up), _side_by_side(self) + _side_by_side(other))  #39 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    @staticmethod  #42 (line in Coconut source)
    def __mempty__() -> DUALTree[T.Any, T.Any, T.Any, T.Any]:  #43 (line in Coconut source)
        return _Empty()  #43 (line in Coconut source)


    if TYPE_CHECKING:  #45 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[_Empty[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)

            if _coconut.isinstance(self, _Leaf):  #47 (line in Coconut source)
                _coconut_case_up_0 = self.up  #47 (line in Coconut source)
                _coconut_case_x_0 = self.value  #47 (line in Coconut source)
                return _Leaf(_coconut_case_up_0, func(_coconut_case_x_0))  #47 (line in Coconut source)
            if _coconut.isinstance(self, _Concat):  #48 (line in Coconut source)
                _coconut_case_up_1 = self.up  #48 (line in Coconut source)
                trees = self.trees  #48 (line in Coconut source)
                return _Concat(  #48 (line in Coconut source)
                    _coconut_case_up_1, tuple((tree.__fmap__(func) for tree in trees)))  #49 (line in Coconut source)
            if _coconut.isinstance(self, _Act):  #51 (line in Coconut source)
                _coconut_case_up_2 = self.up  #51 (line in Coconut source)
                down = self.down  #51 (line in Coconut source)
                _coconut_case_tree_0 = self.tree  #51 (line in Coconut source)
                return _Act(_coconut_case_up_2, down, _coconut_case_tree_0.__fmap__(func))  #51 (line in Coconut source)
            if _coconut.isinstance(self, _Annot):  #52 (line in Coconut source)
                _coconut_case_up_3 = self.up  #52 (line in Coconut source)
                _coconut_case_x_1 = self.annotation  #52 (line in Coconut source)
                _coconut_case_tree_1 = self.tree  #52 (line in Coconut source)
                return _Annot(_coconut_case_up_3, _coconut_case_x_1, _coconut_case_tree_1.__fmap__(func))  #52 (line in Coconut source)
            return self  #53 (line in Coconut source)


    else:  #45 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #45 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #45 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #45 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
            if not _coconut_match_check_1:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, _Leaf):  #47 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Leaf and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, _Leaf, '_Leaf', 2)  #47 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #47 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #47 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_9[0]  #47 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[1]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_1 = True  #47 (line in Coconut source)
                if _coconut_match_check_1:  #47 (line in Coconut source)
                    up = _coconut_match_set_name_up  #47 (line in Coconut source)
                    x = _coconut_match_set_name_x  #47 (line in Coconut source)
                    func = _coconut_match_set_name_func  #47 (line in Coconut source)

                    return _Leaf(up, func(x))  #47 (line in Coconut source)

            if not _coconut_match_check_1:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Concat):  #48 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Concat and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _Concat, '_Concat', 2)  #48 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #48 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_12[0]  #48 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_12[1]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_1 = True  #48 (line in Coconut source)
                if _coconut_match_check_1:  #48 (line in Coconut source)
                    up = _coconut_match_set_name_up  #48 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #48 (line in Coconut source)
                    func = _coconut_match_set_name_func  #48 (line in Coconut source)

                    return _Concat(  #48 (line in Coconut source)
                        up, tuple((tree.__fmap__(func) for tree in trees)))  #49 (line in Coconut source)

            if not _coconut_match_check_1:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, _Act):  #51 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Act and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, _Act, '_Act', 3)  #51 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #51 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_15[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_down = _coconut_match_temp_15[1]  #51 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_15[2]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    up = _coconut_match_set_name_up  #51 (line in Coconut source)
                    down = _coconut_match_set_name_down  #51 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #51 (line in Coconut source)
                    func = _coconut_match_set_name_func  #51 (line in Coconut source)

                    return _Act(up, down, tree.__fmap__(func))  #51 (line in Coconut source)

            if not _coconut_match_check_1:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #52 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, _Annot):  #52 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Annot and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, _Annot, '_Annot', 3)  #52 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_17  #52 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_18[0]  #52 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[1]  #52 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_18[2]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_1 = True  #52 (line in Coconut source)
                if _coconut_match_check_1:  #52 (line in Coconut source)
                    up = _coconut_match_set_name_up  #52 (line in Coconut source)
                    x = _coconut_match_set_name_x  #52 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #52 (line in Coconut source)
                    func = _coconut_match_set_name_func  #52 (line in Coconut source)

                    return _Annot(up, x, tree.__fmap__(func))  #52 (line in Coconut source)

            if not _coconut_match_check_1:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_1 = True  #53 (line in Coconut source)
                if _coconut_match_check_1:  #53 (line in Coconut source)
                    self = _coconut_match_set_name_self  #53 (line in Coconut source)

                    return self  #53 (line in Coconut source)



            if _coconut_match_check_1 is False:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DUALTree = _coconut.class_named(_coconut_py_str('DUALTree'))(_coconut_union_DUALTree)  #21 (line in Coconut source)
class _Empty(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields__LeafU(_coconut.typing.Tuple['_coconut_typevar_U_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #28 (line in Coconut source)
        __match_args__ = ('up',)  #28 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0') -> '_LeafU[_coconut.typing.Any, _coconut_typevar_U_0, _coconut.typing.Any, _coconut.typing.Any]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields__LeafU(_coconut.NamedTuple("_LeafU", [("up", '_coconut_typevar_U_0')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class _LeafU(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('up',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        up: _coconut_typevar_U_0  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up',))  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields__Leaf(_coconut.typing.Tuple['_coconut_typevar_U_0', '_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #29 (line in Coconut source)
        __match_args__ = ('up', 'value')  #29 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', value: '_coconut_typevar_L_0') -> '_Leaf[_coconut.typing.Any, _coconut_typevar_U_0, _coconut.typing.Any, _coconut_typevar_L_0]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def value(self) -> '_coconut_typevar_L_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields__Leaf(_coconut.NamedTuple("_Leaf", [("up", '_coconut_typevar_U_0'), ("value", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class _Leaf(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('up', 'value')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        up: _coconut_typevar_U_0  #29 (line in Coconut source)
        value: _coconut_typevar_L_0  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, value,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'value'))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields__Concat(_coconut.typing.Tuple['_coconut_typevar_U_0', 'T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #30 (line in Coconut source)
        __match_args__ = ('up', 'trees')  #30 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', trees: 'T.Tuple[T.Any, ...]') -> '_Concat[_coconut.typing.Any, _coconut_typevar_U_0, _coconut.typing.Any, _coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def trees(self) -> 'T.Tuple[T.Any, ...]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields__Concat(_coconut.NamedTuple("_Concat", [("up", '_coconut_typevar_U_0'), ("trees", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class _Concat(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('up', 'trees')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        up: _coconut_typevar_U_0  #30 (line in Coconut source)
        trees: T.Tuple[T.Any, ...]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, trees,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'trees'))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields__Act(_coconut.typing.Tuple['_coconut_typevar_U_0', '_coconut_typevar_D_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #31 (line in Coconut source)
        __match_args__ = ('up', 'down', 'tree')  #31 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', down: '_coconut_typevar_D_0', tree: 'T.Any') -> '_Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut.typing.Any, _coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def down(self) -> '_coconut_typevar_D_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def tree(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields__Act(_coconut.NamedTuple("_Act", [("up", '_coconut_typevar_U_0'), ("down", '_coconut_typevar_D_0'), ("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class _Act(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('up', 'down', 'tree')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        up: _coconut_typevar_U_0  #31 (line in Coconut source)
        down: _coconut_typevar_D_0  #31 (line in Coconut source)
        tree: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, down, tree,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'down', 'tree'))  #31 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields__Annot(_coconut.typing.Tuple['_coconut_typevar_U_0', '_coconut_typevar_A_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #32 (line in Coconut source)
        __match_args__ = ('up', 'annotation', 'tree')  #32 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', annotation: '_coconut_typevar_A_0', tree: 'T.Any') -> '_Annot[_coconut.typing.Any, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def annotation(self) -> '_coconut_typevar_A_0':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def tree(self) -> 'T.Any':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields__Annot(_coconut.NamedTuple("_Annot", [("up", '_coconut_typevar_U_0'), ("annotation", '_coconut_typevar_A_0'), ("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class _Annot(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('up', 'annotation', 'tree')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        up: _coconut_typevar_U_0  #32 (line in Coconut source)
        annotation: _coconut_typevar_A_0  #32 (line in Coconut source)
        tree: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, annotation, tree,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'annotation', 'tree'))  #32 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    DUALTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_Empty[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]]  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_DUALTree.__union_variants__ = (_Empty, _LeafU, _Leaf, _Concat, _Act, _Annot)  #21 (line in Coconut source)
    _coconut_union_DUALTree.__union__ = _coconut_union_DUALTree  #21 (line in Coconut source)
    DUALTree = _coconut_union_DUALTree  #21 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    def _side_by_side(tree: T.Any) -> T.Tuple[T.Any, ...]:  #56 (line in Coconut source)

        if _coconut.isinstance(tree, _Concat):  #58 (line in Coconut source)
            trees = tree.trees  #58 (line in Coconut source)
            return trees  #58 (line in Coconut source)
        return (tree,)  #59 (line in Coconut source)


#: empty :: DUALTree d u a l
else:  #56 (line in Coconut source)
    @_coconut_match_params('0 tree', {"tree": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #56 (line in Coconut source)
    def _side_by_side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        if not _coconut_match_check_2:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _Concat):  #58 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Concat and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _Concat, '_Concat', 2)  #58 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_20[1]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_2 = True  #58 (line in Coconut source)
            if _coconut_match_check_2:  #58 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #58 (line in Coconut source)

                return trees  #58 (line in Coconut source)

        if not _coconut_match_check_2:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  #59 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_21  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_2 = True  #59 (line in Coconut source)
            if _coconut_match_check_2:  #59 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #59 (line in Coconut source)

                return (tree,)  #59 (line in Coconut source)




        if _coconut_match_check_2 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _side_by_side', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




empty: DUALTree[T.Any, T.Any, T.Any, T.Any] = _Empty()  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


_coconut_typevar_U_1 = _coconut.typing.TypeVar("_coconut_typevar_U_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #66 (line in Coconut source)

def leaf(up: _coconut_typevar_U_1, x: _coconut_typevar_L_1) -> DUALTree[T.Any, _coconut_typevar_U_1, T.Any, _coconut_typevar_L_1]:  #66 (line in Coconut source)
    """
    leaf :: u -> l -> DUALTree d u a l
    """  #69 (line in Coconut source)
    return _Leaf(up, x)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaf)  #66 (line in Coconut source)


_coconut_typevar_U_2 = _coconut.typing.TypeVar("_coconut_typevar_U_2", infer_variance=True)  #73 (line in Coconut source)

def leafU(up: _coconut_typevar_U_2) -> DUALTree[T.Any, _coconut_typevar_U_2, T.Any, T.Any]:  #73 (line in Coconut source)
    """
    leafU :: u -> DUALTree d u a l
    -- a leaf with only an annotation
    """  #77 (line in Coconut source)
    return _LeafU(up)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leafU)  #73 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)
    def annot(x: _coconut_typevar_A_1, tree: DUALTree[T.Any, T.Any, _coconut_typevar_A_1, T.Any]) -> DUALTree[T.Any, T.Any, _coconut_typevar_A_1, T.Any]:  #81 (line in Coconut source)
        """
    annot :: (Semigroup u, Action d u) => a -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation at its root, which doesn't go anywhere
    """  #81 (line in Coconut source)

        if _coconut.isinstance(tree, _Empty):  #90 (line in Coconut source)
            return empty  #90 (line in Coconut source)
        return _Annot(tree.up, x, tree)  #91 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_match_params('0 x, tree')  #81 (line in Coconut source)
    def annot(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    annot :: (Semigroup u, Action d u) => a -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation at its root, which doesn't go anywhere
    """  #81 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_3:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _Empty):  #90 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Empty and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, _Empty, '_Empty', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)

                return empty  #90 (line in Coconut source)

        if not _coconut_match_check_3:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #91 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_25  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_3 = True  #91 (line in Coconut source)
            if _coconut_match_check_3:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #91 (line in Coconut source)

                return _Annot(tree.up, x, tree)  #91 (line in Coconut source)



        if _coconut_match_check_3 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def annot[A]', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #94 (line in Coconut source)
    def applyD(down: _coconut_typevar_D_1, tree: DUALTree[_coconut_typevar_D_1, T.Any, T.Any, T.Any]) -> DUALTree[_coconut_typevar_D_1, T.Any, T.Any, T.Any]:  #94 (line in Coconut source)
        """
    applyD :: (Semigroup d, Semigroup u, Action d u) => d -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation that goes down from its root
    """  #94 (line in Coconut source)

        if _coconut.isinstance(tree, _Empty):  #103 (line in Coconut source)
            return empty  #103 (line in Coconut source)
        if _coconut.isinstance(tree, _Act):  #104 (line in Coconut source)
            up = tree.up  #104 (line in Coconut source)
            inner = tree.down  #104 (line in Coconut source)
            _coconut_case_tree_2 = tree.tree  #104 (line in Coconut source)
            return _Act(act(down, up), mappend(down, inner), _coconut_case_tree_2)  #104 (line in Coconut source)
        return _Act(act(down, tree.up), down, tree)  #105 (line in Coconut source)


else:  #94 (line in Coconut source)
    @_coconut_match_params('0 down, tree')  #94 (line in Coconut source)
    def applyD(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    applyD :: (Semigroup d, Semigroup u, Action d u) => d -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation that goes down from its root
    """  #94 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_4:  #103 (line in Coconut source)
            if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Empty):  #103 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Empty and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, _Empty, '_Empty', 0)  #103 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_4 = True  #103 (line in Coconut source)
            if _coconut_match_check_4:  #103 (line in Coconut source)

                return empty  #103 (line in Coconut source)

        if not _coconut_match_check_4:  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("down" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Act):  #104 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Act and _coconut.len(_coconut_match_temp_28) == 3 else _coconut_match_data_fields(_coconut_match_temp_28, _Act, '_Act', 3)  #104 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_29[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_29[1]  #104 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_29[2]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_4 = True  #104 (line in Coconut source)
            if _coconut_match_check_4:  #104 (line in Coconut source)
                down = _coconut_match_set_name_down  #104 (line in Coconut source)
                up = _coconut_match_set_name_up  #104 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #104 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #104 (line in Coconut source)

                return _Act(act(down, up), mappend(down, inner), tree)  #104 (line in Coconut source)

        if not _coconut_match_check_4:  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("down" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("down")  #105 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #105 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_30  #105 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_31  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_4 = True  #105 (line in Coconut source)
            if _coconut_match_check_4:  #105 (line in Coconut source)
                down = _coconut_match_set_name_down  #105 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #105 (line in Coconut source)

                return _Act(act(down, tree.up), down, tree)  #105 (line in Coconut source)



        if _coconut_match_check_4 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyD[D]', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




_coconut_typevar_U_3 = _coconut.typing.TypeVar("_coconut_typevar_U_3", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def applyUpre(  #108 (line in Coconut source)
    up: _coconut_typevar_U_3,  #109 (line in Coconut source)
    tree: DUALTree[T.Any, _coconut_typevar_U_3, T.Any, T.Any]  #110 (line in Coconut source)
    ) -> DUALTree[T.Any, _coconut_typevar_U_3, T.Any, T.Any]:  #111 (line in Coconut source)
    """
    applyUpre :: (Semigroup u, Action d u) => u -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation that goes up, before what's gone up from the tree
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(leafU(up), tree)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyUpre)  #108 (line in Coconut source)


_coconut_typevar_U_4 = _coconut.typing.TypeVar("_coconut_typevar_U_4", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def applyUpost(  #119 (line in Coconut source)
    up: _coconut_typevar_U_4,  #120 (line in Coconut source)
    tree: DUALTree[T.Any, _coconut_typevar_U_4, T.Any, T.Any]  #121 (line in Coconut source)
    ) -> DUALTree[T.Any, _coconut_typevar_U_4, T.Any, T.Any]:  #122 (line in Coconut source)
    """
    applyUpost :: (Semigroup u, Action d u) => u -> DUALTree d u a l -> DUALTree d u a l
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(tree, leafU(up))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyUpost)  #119 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def mapU(func: _coconut.typing.Callable[[T.Any], T.Any], tree: DUALTree[T.Any, T.Any, T.Any, T.Any]) -> DUALTree[T.Any, T.Any, T.Any, T.Any]:  #129 (line in Coconut source)
        """
    mapU :: (u -> u') -> DUALTree d u a l -> DUALTree d u' a l
    -- where func(act(d, u)) should be act(d, func(u))
    """  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _LeafU) or _coconut.isinstance(tree, _Leaf) or _coconut.isinstance(tree, _Concat) or _coconut.isinstance(tree, _Act) or _coconut.isinstance(tree, _Annot):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #129 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #138 (line in Coconut source)
            return empty  #138 (line in Coconut source)
        if _coconut.isinstance(tree, _LeafU):  #139 (line in Coconut source)
            _coconut_case_up_4 = tree.up  #139 (line in Coconut source)
            return _LeafU(func(_coconut_case_up_4))  #139 (line in Coconut source)
        if _coconut.isinstance(tree, _Leaf):  #140 (line in Coconut source)
            _coconut_case_up_5 = tree.up  #140 (line in Coconut source)
            _coconut_case_x_2 = tree.value  #140 (line in Coconut source)
            return _Leaf(func(_coconut_case_up_5), _coconut_case_x_2)  #140 (line in Coconut source)
        if _coconut.isinstance(tree, _Concat):  #142 (line in Coconut source)
            _coconut_case_up_6 = tree.up  #142 (line in Coconut source)
            trees = tree.trees  #141 (line in Coconut source)
            return _Concat(  #141 (line in Coconut source)
                func(_coconut_case_up_6), tuple((mapU(func, tree) for tree in trees)))  #142 (line in Coconut source)
        if _coconut.isinstance(tree, _Act):  #144 (line in Coconut source)
            _coconut_case_up_7 = tree.up  #144 (line in Coconut source)
            down = tree.down  #144 (line in Coconut source)
            _coconut_case_tree_3 = tree.tree  #144 (line in Coconut source)
            return _Act(func(_coconut_case_up_7), down, mapU(func, _coconut_case_tree_3))  #144 (line in Coconut source)
        if _coconut.isinstance(tree, _Annot):  #145 (line in Coconut source)
            _coconut_case_up_8 = tree.up  #145 (line in Coconut source)
            _coconut_case_x_3 = tree.annotation  #145 (line in Coconut source)
            _coconut_case_tree_4 = tree.tree  #145 (line in Coconut source)
            return _Annot(func(_coconut_case_up_8), _coconut_case_x_3, mapU(func, _coconut_case_tree_4))  #145 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "tree": 'DUALTree[T.Any, T.Any, T.Any, T.Any]', "return": 'DUALTree[T.Any, T.Any, T.Any, T.Any]'})  #129 (line in Coconut source)
    def mapU(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """
    mapU :: (u -> u') -> DUALTree d u a l -> DUALTree d u' a l
    -- where func(act(d, u)) should be act(d, func(u))
    """  #129 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_5:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _Empty):  #138 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Empty and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, _Empty, '_Empty', 0)  #138 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_5 = True  #138 (line in Coconut source)
            if _coconut_match_check_5:  #138 (line in Coconut source)

                return empty  #138 (line in Coconut source)

        if not _coconut_match_check_5:  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _LeafU):  #139 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _LeafU and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, _LeafU, '_LeafU', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_35[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_5 = True  #139 (line in Coconut source)
            if _coconut_match_check_5:  #139 (line in Coconut source)
                func = _coconut_match_set_name_func  #139 (line in Coconut source)
                up = _coconut_match_set_name_up  #139 (line in Coconut source)

                return _LeafU(func(up))  #139 (line in Coconut source)

        if not _coconut_match_check_5:  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _Leaf):  #140 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Leaf and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, _Leaf, '_Leaf', 2)  #140 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_37[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[1]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_5 = True  #140 (line in Coconut source)
            if _coconut_match_check_5:  #140 (line in Coconut source)
                func = _coconut_match_set_name_func  #140 (line in Coconut source)
                up = _coconut_match_set_name_up  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)

                return _Leaf(func(up), x)  #140 (line in Coconut source)

        if not _coconut_match_check_5:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _Concat):  #141 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _Concat and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, _Concat, '_Concat', 2)  #141 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_39[0]  #141 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_39[1]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_5 = True  #141 (line in Coconut source)
            if _coconut_match_check_5:  #141 (line in Coconut source)
                func = _coconut_match_set_name_func  #141 (line in Coconut source)
                up = _coconut_match_set_name_up  #141 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #141 (line in Coconut source)

                return _Concat(  #141 (line in Coconut source)
                    func(up), tuple((mapU(func, tree) for tree in trees)))  #142 (line in Coconut source)

        if not _coconut_match_check_5:  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, _Act):  #144 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is _Act and _coconut.len(_coconut_match_temp_40) == 3 else _coconut_match_data_fields(_coconut_match_temp_40, _Act, '_Act', 3)  #144 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_41[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_down = _coconut_match_temp_41[1]  #144 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_41[2]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_5 = True  #144 (line in Coconut source)
            if _coconut_match_check_5:  #144 (line in Coconut source)
                func = _coconut_match_set_name_func  #144 (line in Coconut source)
                up = _coconut_match_set_name_up  #144 (line in Coconut source)
                down = _coconut_match_set_name_down  #144 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #144 (line in Coconut source)

                return _Act(func(up), down, mapU(func, tree))  #144 (line in Coconut source)

        if not _coconut_match_check_5:  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, _Annot):  #145 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _Annot and _coconut.len(_coconut_match_temp_42) == 3 else _coconut_match_data_fields(_coconut_match_temp_42, _Annot, '_Annot', 3)  #145 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_43[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[1]  #145 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_43[2]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_5 = True  #145 (line in Coconut source)
            if _coconut_match_check_5:  #145 (line in Coconut source)
                func = _coconut_match_set_name_func  #145 (line in Coconut source)
                up = _coconut_match_set_name_up  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #145 (line in Coconut source)

                return _Annot(func(up), x, mapU(func, tree))  #145 (line in Coconut source)



        if _coconut_match_check_5 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapU', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




if TYPE_CHECKING:  #148 (line in Coconut source)
    _coconut_typevar_U_5 = _coconut.typing.TypeVar("_coconut_typevar_U_5", infer_variance=True)  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def getU(tree: DUALTree[T.Any, _coconut_typevar_U_5, T.Any, T.Any]) -> Maybe[_coconut_typevar_U_5]:  #148 (line in Coconut source)
        """
    getU :: DUALTree d u a l -> Maybe u
    -- everything that's gone up
    """  #148 (line in Coconut source)

        if _coconut.isinstance(tree, _Empty):  #154 (line in Coconut source)
            return nothing  #154 (line in Coconut source)
        return Just(tree.up)  #155 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 tree')  #148 (line in Coconut source)
    def getU(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """
    getU :: DUALTree d u a l -> Maybe u
    -- everything that's gone up
    """  #148 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not _coconut_match_check_6:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, _Empty):  #154 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is _Empty and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, _Empty, '_Empty', 0)  #154 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_6 = True  #154 (line in Coconut source)
            if _coconut_match_check_6:  #154 (line in Coconut source)

                return nothing  #154 (line in Coconut source)

        if not _coconut_match_check_6:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  #155 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_46  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_6 = True  #155 (line in Coconut source)
            if _coconut_match_check_6:  #155 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #155 (line in Coconut source)

                return _coconut_tail_call_of(Just)(tree.up)  #155 (line in Coconut source)



        if _coconut_match_check_6 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getU[U]', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def foldDUAL(  #158 (line in Coconut source)
    leaf_func: _coconut.typing.Callable[[_coconut_typevar_D_2, _coconut_typevar_L_2], _coconut_typevar_R_0],  #159 (line in Coconut source)
    leaf_u: _coconut_typevar_R_0,  #160 (line in Coconut source)
    con: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_R_0]], _coconut_typevar_R_0],  #161 (line in Coconut source)
    down: _coconut.typing.Callable[[_coconut_typevar_D_2, _coconut_typevar_R_0], _coconut_typevar_R_0],  #162 (line in Coconut source)
    ann: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_R_0], _coconut_typevar_R_0],  #163 (line in Coconut source)
    tree: DUALTree[_coconut_typevar_D_2, T.Any, _coconut_typevar_A_2, _coconut_typevar_L_2]  #164 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_R_0]:  #165 (line in Coconut source)
    """
    foldDUAL
        :: (Semigroup d, Monoid d)
        => (d -> l -> r) -> r -> (NonEmpty r -> r) -> (d -> r -> r) -> (a -> r -> r) -> DUALTree d u a l -> Maybe r
    -- with functions for a leaf (which is given everything that's gone down to
    --  it), an empty leaf, trees next to each other, an annotation that goes
    --  down, and one that doesn't
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_folded)(  #174 (line in Coconut source)
        leaf_func,  #175 (line in Coconut source)
        leaf_u,  #176 (line in Coconut source)
        con,  #177 (line in Coconut source)
        lambda _above, d, r: down(d, r),  #178 (line in Coconut source)
        lambda _above, x, r: ann(x, r),  #179 (line in Coconut source)
        tree)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldDUAL)  #158 (line in Coconut source)


_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def _folded(  #184 (line in Coconut source)
    leaf_func: _coconut.typing.Callable[[_coconut_typevar_D_3, _coconut_typevar_L_3], _coconut_typevar_R_1],  #185 (line in Coconut source)
    leaf_u: _coconut_typevar_R_1,  #186 (line in Coconut source)
    con: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_R_1]], _coconut_typevar_R_1],  #187 (line in Coconut source)
    down: _coconut.typing.Callable[[_coconut_typevar_D_3, _coconut_typevar_D_3, _coconut_typevar_R_1], _coconut_typevar_R_1],  #188 (line in Coconut source)
    ann: _coconut.typing.Callable[[_coconut_typevar_D_3, _coconut_typevar_A_3, _coconut_typevar_R_1], _coconut_typevar_R_1],  #189 (line in Coconut source)
    tree: DUALTree[_coconut_typevar_D_3, T.Any, _coconut_typevar_A_3, _coconut_typevar_L_3]  #190 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_R_1]:  #191 (line in Coconut source)
    """foldDUAL, whose functions for annotations also get what's gone down to them."""  #192 (line in Coconut source)
    if (_coconut.isinstance)(tree, _Empty):  #193 (line in Coconut source)
        return nothing  #194 (line in Coconut source)

    # each result is made from the ones after it, which are all of what's below it
    if TYPE_CHECKING:  #197 (line in Coconut source)
        def join(done: T.Any, place: T.Any) -> T.Any:  #197 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #197 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #197 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = place[1]  #197 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _LeafU) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _Leaf) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _Concat):  #197 (line in Coconut source)
                        pass  #197 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _Act):  #197 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #197 (line in Coconut source)
                        if _coconut.isinstance(done, _coconut.tuple) and _coconut.len(done) == 2:  #197 (line in Coconut source)
                            pass  #197 (line in Coconut source)
                        else:  #197 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(done, done if not _coconut.isinstance(done, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #197 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _Annot):  #197 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #197 (line in Coconut source)
                        if _coconut.isinstance(done, _coconut.tuple) and _coconut.len(done) == 2:  #197 (line in Coconut source)
                            pass  #197 (line in Coconut source)
                        else:  #197 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(done, done if not _coconut.isinstance(done, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #197 (line in Coconut source)
                    else:  #197 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #197 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((place,)))  #199 (line in Coconut source)
            if _coconut.isinstance(place, _coconut.abc.Sequence) and not _coconut.isinstance(place, (_coconut.str, _coconut.bytes)) and _coconut.len(place) == 2 and _coconut.bool():  #199 (line in Coconut source)
                _coconut_case_item_0 = place[1]  # pyright: ignore[reportGeneralTypeIssues]  #199 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _LeafU)  #199 (line in Coconut source)
                return (leaf_u, done)  #199 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((place,)))  #200 (line in Coconut source)
            if _coconut.isinstance(place, _coconut.abc.Sequence) and not _coconut.isinstance(place, (_coconut.str, _coconut.bytes)) and _coconut.len(place) == 2 and _coconut.bool():  #200 (line in Coconut source)
                _coconut_case_item_1 = place[1]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, _Leaf)  #200 (line in Coconut source)
                _coconut_case_above_0 = place[0]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
                _coconut_case_x_4 = _coconut_case_item_1.value  #200 (line in Coconut source)
                return (leaf_func(_coconut_case_above_0, _coconut_case_x_4), done)  #200 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((done,)))  #201 (line in Coconut source)
            _coconut_case_item_2 = done  #201 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((place,)))  #201 (line in Coconut source)
            _coconut_case_item_3 = place  #201 (line in Coconut source)
            if _coconut.bool():  #201 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #201 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 2  #201 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #201 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_3) == 2  #201 (line in Coconut source)
                _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #201 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, _Act)  #201 (line in Coconut source)
                _coconut_case_r_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #201 (line in Coconut source)
                _coconut_case_done_0 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #201 (line in Coconut source)
                _coconut_case_above_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #201 (line in Coconut source)
                d = _coconut_case_item_4.down  #201 (line in Coconut source)
                return (down(_coconut_case_above_1, d, _coconut_case_r_0), _coconut_case_done_0)  #201 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((done,)))  #202 (line in Coconut source)
            _coconut_case_item_5 = done  #202 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((place,)))  #202 (line in Coconut source)
            _coconut_case_item_6 = place  #202 (line in Coconut source)
            if _coconut.bool():  #202 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #202 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_5) == 2  #202 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #202 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_6) == 2  #202 (line in Coconut source)
                _coconut_case_item_7 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_7, _Annot)  #202 (line in Coconut source)
                _coconut_case_r_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
                _coconut_case_done_1 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
                _coconut_case_above_2 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
                _coconut_case_x_5 = _coconut_case_item_7.annotation  #202 (line in Coconut source)
                return (ann(_coconut_case_above_2, _coconut_case_x_5, _coconut_case_r_1), _coconut_case_done_1)  #202 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((place,)))  #203 (line in Coconut source)
            if _coconut.isinstance(place, _coconut.abc.Sequence) and not _coconut.isinstance(place, (_coconut.str, _coconut.bytes)) and _coconut.len(place) == 2 and _coconut.bool():  #203 (line in Coconut source)
                _coconut_case_item_8 = place[1]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_8, _Concat)  #203 (line in Coconut source)
                trees = _coconut_case_item_8.trees  #203 (line in Coconut source)
                stacks = (list)(_coconut_iter_getitem(iterate(_coconut.operator.itemgetter((1)), done), _coconut.slice(None, len(trees) + 1)))  #204 (line in Coconut source)
                return (con([stack[0] for stack in stacks[:-1]]), stacks[-1])  #205 (line in Coconut source)

            raise _coconut.NotImplementedError  #197 (line in Coconut source)
    else:  #197 (line in Coconut source)
        @_coconut_match_params('2 done, place', {"done": 'T.Any', "place": 'T.Any', "return": 'T.Any'}, closure={"T": lambda: T})  #197 (line in Coconut source)
        def join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #197 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
            if not _coconut_match_check_7:  #199 (line in Coconut source)
                if not TYPE_CHECKING:  #199 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #199 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #199 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #199 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[1]  #199 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_47, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_47) == 2):  #199 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47[1]  #199 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_48, _LeafU):  #199 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _LeafU and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, _LeafU, '_LeafU', 1)  #199 (line in Coconut source)
                                if _coconut_match_temp_49 is not None:  #199 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                        _coconut_match_check_7 = True  #199 (line in Coconut source)
                    if _coconut_match_check_7:  #199 (line in Coconut source)
                        done = _coconut_match_set_name_done  #199 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #199 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, (_, _LeafU(_)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)

                        return (leaf_u, done)  #199 (line in Coconut source)

            if not _coconut_match_check_7:  #200 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #200 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #200 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[1]  #200 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_50, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_50) == 2):  #200 (line in Coconut source)
                            _coconut_match_set_name_above = _coconut_match_temp_50[0]  #200 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_50[1]  #200 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_51, _Leaf):  #200 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is _Leaf and _coconut.len(_coconut_match_temp_51) == 2 else _coconut_match_data_fields(_coconut_match_temp_51, _Leaf, '_Leaf', 2)  #200 (line in Coconut source)
                                if _coconut_match_temp_52 is not None:  #200 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_52[1]  #200 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                        _coconut_match_check_7 = True  #200 (line in Coconut source)
                    if _coconut_match_check_7:  #200 (line in Coconut source)
                        done = _coconut_match_set_name_done  #200 (line in Coconut source)
                        above = _coconut_match_set_name_above  #200 (line in Coconut source)
                        x = _coconut_match_set_name_x  #200 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)):  #200 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, (above, _Leaf(_, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)

                        return (leaf_func(above, x), done)  #200 (line in Coconut source)

            if not _coconut_match_check_7:  #201 (line in Coconut source)
                if not TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #201 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_1 == 2 else -1  #201 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #201 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #201 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[0]  #201 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[1]  #201 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 2) and ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) == 2):  #201 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_53[0]  #201 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_53[1]  #201 (line in Coconut source)
                            _coconut_match_set_name_above = _coconut_match_temp_54[0]  #201 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_temp_54[1]  #201 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_55, _Act):  #201 (line in Coconut source)
                                _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is _Act and _coconut.len(_coconut_match_temp_55) == 3 else _coconut_match_data_fields(_coconut_match_temp_55, _Act, '_Act', 3)  #201 (line in Coconut source)
                                if _coconut_match_temp_56 is not None:  #201 (line in Coconut source)
                                    _coconut_match_set_name_d = _coconut_match_temp_56[1]  #201 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                        _coconut_match_check_7 = True  #201 (line in Coconut source)
                    if _coconut_match_check_7:  #201 (line in Coconut source)
                        r = _coconut_match_set_name_r  #201 (line in Coconut source)
                        done = _coconut_match_set_name_done  #201 (line in Coconut source)
                        above = _coconut_match_set_name_above  #201 (line in Coconut source)
                        d = _coconut_match_set_name_d  #201 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #201 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((r, done), (above, _Act(_, d, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)

                        return (down(above, d, r), done)  #201 (line in Coconut source)

            if not _coconut_match_check_7:  #202 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #202 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #202 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_args[0]  #202 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[1]  #202 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 2) and ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 2):  #202 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_57[0]  #202 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_57[1]  #202 (line in Coconut source)
                            _coconut_match_set_name_above = _coconut_match_temp_58[0]  #202 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut_match_temp_58[1]  #202 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_59, _Annot):  #202 (line in Coconut source)
                                _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is _Annot and _coconut.len(_coconut_match_temp_59) == 3 else _coconut_match_data_fields(_coconut_match_temp_59, _Annot, '_Annot', 3)  #202 (line in Coconut source)
                                if _coconut_match_temp_60 is not None:  #202 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_60[1]  #202 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                                        _coconut_match_check_7 = True  #202 (line in Coconut source)
                    if _coconut_match_check_7:  #202 (line in Coconut source)
                        r = _coconut_match_set_name_r  #202 (line in Coconut source)
                        done = _coconut_match_set_name_done  #202 (line in Coconut source)
                        above = _coconut_match_set_name_above  #202 (line in Coconut source)
                        x = _coconut_match_set_name_x  #202 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #202 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((r, done), (above, _Annot(_, x, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)

                        return (ann(above, x, r), done)  #202 (line in Coconut source)

            if not _coconut_match_check_7:  #203 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #203 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #203 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_args[1]  #203 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_61, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_61) == 2):  #203 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #203 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, _Concat):  #203 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _Concat and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, _Concat, '_Concat', 2)  #203 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #203 (line in Coconut source)
                                    _coconut_match_set_name_trees = _coconut_match_temp_63[1]  #203 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                                        _coconut_match_check_7 = True  #203 (line in Coconut source)
                    if _coconut_match_check_7:  #203 (line in Coconut source)
                        done = _coconut_match_set_name_done  #203 (line in Coconut source)
                        trees = _coconut_match_set_name_trees  #203 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #203 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, (_, _Concat(_, trees)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)

                        stacks = (list)(_coconut_iter_getitem(iterate(_coconut.operator.itemgetter((1)), done), _coconut.slice(None, len(trees) + 1)))  #204 (line in Coconut source)
                        return (con([stack[0] for stack in stacks[:-1]]), stacks[-1])  #205 (line in Coconut source)


            if _coconut_match_check_7 is False:  #197 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def join', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




    return _coconut_tail_call_of(Just)(reduce(join, reversed(_places(tree)), ())[0])  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #184 (line in Coconut source)


def _places(tree: DUALTree[T.Any, T.Any, T.Any, T.Any]) -> T.List[T.Any]:  #210 (line in Coconut source)
    """Every tree in this one, each before those inside it, with what's gone down to it."""  #211 (line in Coconut source)
    return (list)(unfold(_next_place, ((mempty, tree), ())))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #210 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    def _next_place(stack: T.Any) -> T.Any:  #215 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #215 (line in Coconut source)
            if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 0 or _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #215 (line in Coconut source)
                pass  #215 (line in Coconut source)
            else:  #215 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #215 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #217 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 0:  #217 (line in Coconut source)
            return None  #217 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #218 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2:  #218 (line in Coconut source)
            place = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            rest = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            above, tree = place  #219 (line in Coconut source)
            return (  #220 (line in Coconut source)
                place,  #221 (line in Coconut source)
                reduce(  #222 (line in Coconut source)
                    lambda stack, below: (below, stack), reversed(_below(above, tree)), rest))  #223 (line in Coconut source)


        raise _coconut.NotImplementedError  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_match_params('1 stack', {"stack": 'T.Any', "return": 'T.Any'})  #215 (line in Coconut source)
    def _next_place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        if not _coconut_match_check_8:  #217 (line in Coconut source)
            if not TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #217 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 0:  #217 (line in Coconut source)
                if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #217 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 0):  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_8 = True  #217 (line in Coconut source)
                if _coconut_match_check_8:  #217 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #217 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)

                    return None  #217 (line in Coconut source)

        if not _coconut_match_check_8:  #218 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #218 (line in Coconut source)
                if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0]  #218 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) == 2):  #218 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_65[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_65[1]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_8 = True  #218 (line in Coconut source)
                if _coconut_match_check_8:  #218 (line in Coconut source)
                    place = _coconut_match_set_name_place  #218 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #218 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #218 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((place, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)

                    above, tree = place  #219 (line in Coconut source)
                    return (place,  #221 (line in Coconut source)
                        reduce(  #222 (line in Coconut source)
                            lambda stack, below: (below, stack), reversed(_below(above, tree)), rest))  #223 (line in Coconut source)



        if _coconut_match_check_8 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_place', _coconut_match_args, _coconut_match_kwargs)  #215 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    def _below(above: T.Any, tree: T.Any) -> T.List[T.Any]:  #228 (line in Coconut source)

        if _coconut.isinstance(tree, _Concat):  #230 (line in Coconut source)
            trees = tree.trees  #230 (line in Coconut source)
            return [(above, tree) for tree in trees]  #230 (line in Coconut source)
        if _coconut.isinstance(tree, _Act):  #231 (line in Coconut source)
            d = tree.down  #231 (line in Coconut source)
            _coconut_case_tree_5 = tree.tree  #231 (line in Coconut source)
            return [(mappend(above, d), _coconut_case_tree_5),]  #231 (line in Coconut source)
        if _coconut.isinstance(tree, _Annot):  #232 (line in Coconut source)
            _coconut_case_tree_6 = tree.tree  #232 (line in Coconut source)
            return [(above, _coconut_case_tree_6),]  #232 (line in Coconut source)
        return []  #233 (line in Coconut source)


else:  #228 (line in Coconut source)
    @_coconut_match_params('2 above, tree', {"above": 'T.Any', "tree": 'T.Any', "return": 'T.List[T.Any]'})  #228 (line in Coconut source)
    def _below(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        if not _coconut_match_check_9:  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("above" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _Concat):  #230 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is _Concat and _coconut.len(_coconut_match_temp_66) == 2 else _coconut_match_data_fields(_coconut_match_temp_66, _Concat, '_Concat', 2)  #230 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_67[1]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_9 = True  #230 (line in Coconut source)
            if _coconut_match_check_9:  #230 (line in Coconut source)
                above = _coconut_match_set_name_above  #230 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #230 (line in Coconut source)

                return [(above, tree) for tree in trees]  #230 (line in Coconut source)

        if not _coconut_match_check_9:  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("above" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_args[0]  #231 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, _Act):  #231 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is _Act and _coconut.len(_coconut_match_temp_68) == 3 else _coconut_match_data_fields(_coconut_match_temp_68, _Act, '_Act', 3)  #231 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_69[1]  #231 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_69[2]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_9 = True  #231 (line in Coconut source)
            if _coconut_match_check_9:  #231 (line in Coconut source)
                above = _coconut_match_set_name_above  #231 (line in Coconut source)
                d = _coconut_match_set_name_d  #231 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #231 (line in Coconut source)

                return [(mappend(above, d), tree),]  #231 (line in Coconut source)

        if not _coconut_match_check_9:  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("above" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, _Annot):  #232 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is _Annot and _coconut.len(_coconut_match_temp_70) == 3 else _coconut_match_data_fields(_coconut_match_temp_70, _Annot, '_Annot', 3)  #232 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_71[2]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_9 = True  #232 (line in Coconut source)
            if _coconut_match_check_9:  #232 (line in Coconut source)
                above = _coconut_match_set_name_above  #232 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #232 (line in Coconut source)

                return [(above, tree),]  #232 (line in Coconut source)

        if not _coconut_match_check_9:  #233 (line in Coconut source)
            if _coconut_match_args_len == 2:  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_9 = True  #233 (line in Coconut source)
            if _coconut_match_check_9:  #233 (line in Coconut source)

                return []  #233 (line in Coconut source)



        if _coconut_match_check_9 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _below', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_L_4 = _coconut.typing.TypeVar("_coconut_typevar_L_4", infer_variance=True)  #236 (line in Coconut source)

def flatten(tree: DUALTree[_coconut_typevar_D_4, T.Any, T.Any, _coconut_typevar_L_4]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_L_4, _coconut_typevar_D_4])]:  #236 (line in Coconut source)
    """
    flatten :: (Semigroup d, Monoid d) => DUALTree d u a l -> [(l, d)]
    -- each value at a leaf, with everything that's gone down to it
    """  #240 (line in Coconut source)
    return [  #241 (line in Coconut source)
        (node.value, above)  #242 (line in Coconut source)
        for above, node in ([] if (_coconut.isinstance)(tree, _Empty) else _places(tree))  #243 (line in Coconut source)
        if (_coconut.isinstance)(node, _Leaf)]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #236 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "DUALTree",  #249 (line in Coconut source)
    "empty",  #250 (line in Coconut source)
    "leaf",  #251 (line in Coconut source)
    "leafU",  #252 (line in Coconut source)
    "annot",  #253 (line in Coconut source)
    "applyD",  #254 (line in Coconut source)
    "applyUpre",  #255 (line in Coconut source)
    "applyUpost",  #256 (line in Coconut source)
    "mapU",  #257 (line in Coconut source)
    "getU",  #258 (line in Coconut source)
    "foldDUAL",  #259 (line in Coconut source)
    "flatten"]  #260 (line in Coconut source)
