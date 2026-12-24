#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6e2c65fb

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/tests/test_fingertree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the fingertree package: Data.FingerTree, Data.PriorityQueue.FingerTree, and Data.IntervalMap.FingerTree."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
from random import Random  #4 (line in Coconut source)

from prelude.Prelude import Just  #6 (line in Coconut source)
from prelude.Prelude import nothing  #6 (line in Coconut source)
from prelude.Prelude import show  #6 (line in Coconut source)
from prelude.Prelude import fmap  #6 (line in Coconut source)
from prelude.Prelude import mappend  #6 (line in Coconut source)
from prelude.Prelude import mempty  #6 (line in Coconut source)
from prelude.Prelude import traverse  #6 (line in Coconut source)
from prelude.Data.Monoid import Sum  #7 (line in Coconut source)
from prelude.Data.Monoid import Max  #7 (line in Coconut source)
import prelude.Data.FingerTree as F  #8 (line in Coconut source)
import prelude.Data.IntervalMap.FingerTree as I  #9 (line in Coconut source)
import prelude.Data.PriorityQueue.FingerTree as Q  #10 (line in Coconut source)


class Item(_coconut.typing.NamedTuple("Item", [("value", 'int')])):  #13 (line in Coconut source)
    """An element whose measure is how many there are, and the list of them (which isn't commutative)."""  #14 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('value',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        value: int  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    def __measure__(self):  #16 (line in Coconut source)
        return (Sum(1), [self.value,])  #16 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #16 (line in Coconut source)

def items(*values):  #19 (line in Coconut source)
    return (list)(map(Item, values))  #19 (line in Coconut source)



@_coconut_tco  #22 (line in Coconut source)
def tree(*values):  #22 (line in Coconut source)
    return _coconut_tail_call_of(F.fromList)(items(*values))  #22 (line in Coconut source)



def ok(t, values) -> bool:  #25 (line in Coconut source)
    """Whether t has exactly these values, and its cached measures, at every depth, are right."""  #26 (line in Coconut source)
    return list(t) == items(*values) and all(valid(t.tree)) and (  #27 (line in Coconut source)
        not values or F.measure(t) == (Sum(len(values)), list(values)))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok)  #25 (line in Coconut source)


def leaves(x):  #32 (line in Coconut source)
    return ((list)((flatten)((map)(leaves, x.items))) if (isinstance)(x, F._Node) else [x,])  #33 (line in Coconut source)



@_coconut_match_params('1 _coconut_match_arg_0')  #37 (line in Coconut source)
def valid(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

    _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

    if TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_match_args_orig = _coconut_match_args  #37 (line in Coconut source)
    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
    if not _coconut_match_check_0:  #38 (line in Coconut source)
        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_match_set_name_total = _coconut_sentinel  #38 (line in Coconut source)
            _coconut_match_set_name_front = _coconut_sentinel  #38 (line in Coconut source)
            _coconut_match_set_name_middle = _coconut_sentinel  #38 (line in Coconut source)
            _coconut_match_set_name_back = _coconut_sentinel  #38 (line in Coconut source)
            total = _coconut_sentinel  #38 (line in Coconut source)
            front = _coconut_sentinel  #38 (line in Coconut source)
            middle = _coconut_sentinel  #38 (line in Coconut source)
            back = _coconut_sentinel  #38 (line in Coconut source)
        if _coconut_match_args_len == 1:  #38 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_0, F._Deep):  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, F._Deep, 'F._Deep', 4)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                    _coconut_match_set_name_total = _coconut_match_temp_1[0]  #38 (line in Coconut source)
                    _coconut_match_set_name_front = _coconut_match_temp_1[1]  #38 (line in Coconut source)
                    _coconut_match_set_name_middle = _coconut_match_temp_1[2]  #38 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_1[3]  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
        if _coconut_match_check_0:  #38 (line in Coconut source)
            total = _coconut_match_set_name_total  #38 (line in Coconut source)
            front = _coconut_match_set_name_front  #38 (line in Coconut source)
            middle = _coconut_match_set_name_middle  #38 (line in Coconut source)
            back = _coconut_match_set_name_back  #38 (line in Coconut source)

            return [1 <= len(front) <= 4 and 1 <= len(back) <= 4,  #39 (line in Coconut source)
                total[1] == [  #40 (line in Coconut source)
                    x.value  #41 (line in Coconut source)
                    for part in (front, F._items(middle), back)  #42 (line in Coconut source)
                    for node in part  #43 (line in Coconut source)
                    for x in leaves(node)],  #44 (line in Coconut source)
                *valid(middle)]  #46 (line in Coconut source)

    if not _coconut_match_check_0:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
        if _coconut_match_args_len == 1:  #48 (line in Coconut source)
            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                _coconut_match_check_0 = True  #48 (line in Coconut source)
        if _coconut_match_check_0:  #48 (line in Coconut source)

            return [True,]  #48 (line in Coconut source)



    if _coconut_match_check_0 is False:  #37 (line in Coconut source)
        raise _coconut_FunctionMatchError('case def valid:', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)



sizes = [*range(40), 100, 257]  #51 (line in Coconut source)


def test_ends():  #54 (line in Coconut source)
    assert all((ok(tree(*range(n)), range(n)) for n in sizes))  #55 (line in Coconut source)
    assert all((ok(reduce(F.snoc, items(*range(n)), F.empty), range(n)) for n in sizes))  #56 (line in Coconut source)
    assert all(  #57 (line in Coconut source)
        (ok(reduce(lambda t, x: F.cons(x, t), items(*range(n)), F.empty), range(n)[::-1])  #58 (line in Coconut source)
        for n in sizes))  #59 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #62 (line in Coconut source)
    def view_values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #62 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #63 (line in Coconut source)
                x = _coconut_sentinel  #63 (line in Coconut source)
                rest = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, F.ConsL):  #63 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #63 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #63 (line in Coconut source)

                return (x.value, ok(rest, [y.value for y in rest])), rest  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #64 (line in Coconut source)
                rest = _coconut_sentinel  #64 (line in Coconut source)
                x = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, F.SnocR):  #64 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, F.SnocR, 'F.SnocR', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_5[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)

                return (x.value, ok(rest, [y.value for y in rest])), rest  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)

                return None  #65 (line in Coconut source)


        if _coconut_match_check_1 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def view_values:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)



    def views(t, view):  #67 (line in Coconut source)
        return [*unfold(_coconut_base_compose(view, (view_values, 0, False)), t),]  #67 (line in Coconut source)

    assert views(tree(*range(100)), F.viewl) == [(i, True) for i in range(100)]  #68 (line in Coconut source)
    assert views(tree(*range(100)), F.viewr) == [(i, True) for i in range(100)][::-1]  #69 (line in Coconut source)
    assert F.viewl(F.empty) == F.EmptyL() and F.viewr(F.empty) == F.EmptyR()  #70 (line in Coconut source)
    assert F.null(F.empty) and not F.null(F.singleton(Item(1)))  #71 (line in Coconut source)



def test_append():  #74 (line in Coconut source)
    assert all(  #75 (line in Coconut source)
        (ok((F.append)(tree(*range(m)), tree(*range(m, m + n))), range(m + n))  #76 (line in Coconut source)
        for m in sizes  #77 (line in Coconut source)
        for n in sizes))  #78 (line in Coconut source)
    assert (  #80 (line in Coconut source)
        (mappend)(tree(1, 2), tree(3)) == tree(1, 2, 3)  #81 (line in Coconut source)
        and (mappend)(mempty, tree(1)) == tree(1))  #82 (line in Coconut source)



def test_split_and_search():  #86 (line in Coconut source)
    assert all(  #87 (line in Coconut source)
        (ok(before, range(k)) and ok(after, range(k, n))  #88 (line in Coconut source)
        for n in sizes for k in range(n + 1)  #89 (line in Coconut source)
        for before, after in [F.split(lambda m: m[0].getSum > k, tree(*range(n))),]))  #90 (line in Coconut source)
    t = tree(*range(50))  #92 (line in Coconut source)
    assert (  #93 (line in Coconut source)
        F.takeUntil(lambda m: sum(m[1]) > 10, t) == tree(0, 1, 2, 3, 4)  #94 (line in Coconut source)
        and len(F.dropUntil(lambda m: sum(m[1]) > 10, t)) == 45)  #95 (line in Coconut source)

    @_coconut_tco  #98 (line in Coconut source)
    def search_at(k):  #98 (line in Coconut source)
        return _coconut_tail_call_of(F.search)(  #98 (line in Coconut source)
            lambda before, after: before[0].getSum > k and after[0].getSum < 50 - k, t)  #99 (line in Coconut source)

    assert all(  #101 (line in Coconut source)
        (ok(left, range(k)) and x == Item(k) and ok(right, range(k + 1, 50))  #102 (line in Coconut source)
        for k in range(50) for left, x, right in [T.cast(T.Any, search_at(k)),]))  #103 (line in Coconut source)
    assert (  #105 (line in Coconut source)
        F.search(lambda *_: True, t) == F.OnLeft()  #106 (line in Coconut source)
        and F.search(lambda *_: False, t) == F.OnRight())  #107 (line in Coconut source)



def test_transforming():  #111 (line in Coconut source)
    t = tree(*range(30))  #112 (line in Coconut source)
    assert ok(F.reverse(t), range(30)[::-1])  #113 (line in Coconut source)
    assert ok(F.fmap_(lambda x: Item(x.value * 2), t), range(0, 60, 2))  #114 (line in Coconut source)
    assert ok(  #115 (line in Coconut source)
        F.fmapWithPos(lambda before, x: Item(before[0].getSum * 100 + x.value), t),  #116 (line in Coconut source)
        [101 * i for i in range(30)])  #117 (line in Coconut source)
    assert ok(  #119 (line in Coconut source)
        F.fmapWithContext(  #120 (line in Coconut source)
            lambda before, x, after: Item(sum(before[1]) + x.value + sum(after[1])), t),  #121 (line in Coconut source)
        [sum(range(30)),] * 30)  #123 (line in Coconut source)
    assert (  #125 (line in Coconut source)
        list(F.unsafeFmap(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), t)) == [*range(30),]  #126 (line in Coconut source)
        and F.measure(F.unsafeFmap(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), t)) == F.measure(t))  #127 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        F.foldlWithPos(  #130 (line in Coconut source)
            lambda acc, before, x: acc + [(before[0].getSum, x.value),], [], tree(5, 6))  #131 (line in Coconut source)
        == [(0, 5), (1, 6)])  #133 (line in Coconut source)
    assert (  #135 (line in Coconut source)
        F.foldrWithPos(  #136 (line in Coconut source)
            lambda before, x, acc: acc + [(before[0].getSum, x.value),], [], tree(5, 6))  #137 (line in Coconut source)
        == [(1, 6), (0, 5)])  #139 (line in Coconut source)
    assert F.foldlWithContext(lambda acc, b, x, a: acc + [(b[1], x.value, a[1]),], [], tree(5, 6)) == [  #141 (line in Coconut source)
        ([], 5, [6,]), ([5,], 6, [])]  #142 (line in Coconut source)
    assert F.foldrWithContext(lambda b, x, a, acc: acc + [(b[1], x.value, a[1]),], [], tree(5, 6)) == [  #144 (line in Coconut source)
        ([5,], 6, []), ([], 5, [6,])]  #145 (line in Coconut source)
    assert F.traverse_(lambda x: Just(Item(x.value + 1)), t) == Just(tree(*range(1, 31)))  #147 (line in Coconut source)
    assert F.traverse_(lambda x: nothing if x.value == 7 else Just(x), t) == nothing  #148 (line in Coconut source)
    assert F.traverseWithPos(lambda before, x: [Item(len(before[1])), x], tree(8, 9)) == [  #149 (line in Coconut source)
        tree(0, 1), tree(0, 9), tree(8, 1), tree(8, 9)]  #150 (line in Coconut source)
    assert (list)((map)(list, F.unsafeTraverse(lambda x: [x.value, -x.value], tree(1, 2)))) == [  #152 (line in Coconut source)
        [1, 2], [1, -2], [-1, 2], [-1, -2]]  #153 (line in Coconut source)
    assert (  #155 (line in Coconut source)
        show(tree(1)) == "fromList [Item 1]"  #156 (line in Coconut source)
        and repr(tree(1)) == "fromList([Item(value=1)])")  #157 (line in Coconut source)



def test_words():  #161 (line in Coconut source)
    class Word_(_coconut.collections.namedtuple("Word_", ('text',))):  #162 (line in Coconut source)
        __slots__ = ()  #162 (line in Coconut source)
        _coconut_is_data = True  #162 (line in Coconut source)
        __match_args__ = ('text',)  #162 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
        def __eq__(self, other):  #162 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
        def __hash__(self):  #162 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
        if not TYPE_CHECKING:  #162 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)

        def __measure__(self):  #163 (line in Coconut source)
            return (Sum(1), Sum(len(self.text)), Max(len(self.text)))  #163 (line in Coconut source)


    words = F.fromList(map(Word_, ["finger", "trees", "are", "fun"]))  #165 (line in Coconut source)
    assert F.measure(words) == (Sum(4), Sum(17), Max(6))  #166 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(length.getSum > 12) for [_coconut_wildcard, length, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #167 (line in Coconut source)
    else:  #167 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #167 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
            _coconut_match_check_2 = False  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_sentinel  #167 (line in Coconut source)
                length = _coconut_sentinel  #167 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #167 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #167 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_6[1]  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_2 = True  #167 (line in Coconut source)
            if _coconut_match_check_2:  #167 (line in Coconut source)
                length = _coconut_match_set_name_length  #167 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #167 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert F.split((def ((_, length, _)) => length.getSum > 12), words) |> map$(len) |> list == [2, 2]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)
            if _coconut_match_check_2 is False:  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert F.split((def ((_, length, _)) => length.getSum > 12), words) |> map$(len) |> list == [2, 2]', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            return length.getSum > 12  #167 (line in Coconut source)

    assert (list)((map)(len, F.split((((lambda _coconut_lambda_arg_0: ([(length.getSum > 12) for [_coconut_wildcard, length, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), words))) == [2, 2]  #167 (line in Coconut source)



def test_priority_queue():  #170 (line in Coconut source)
    q = Q.fromList([(2, "eat"), (1, "cook"), (2, "wash up")])  #171 (line in Coconut source)
    assert Q.minView(q) == Just(("cook", Q.fromList([(2, "eat"), (2, "wash up")])))  #172 (line in Coconut source)
    assert list(q) == ["cook", "eat", "wash up"] and len(q) == 3  #173 (line in Coconut source)
    assert list(Q.add(2, "last", Q.insert(2, "first", q))) == [  #174 (line in Coconut source)
        "cook", "first", "eat", "wash up", "last"]  #175 (line in Coconut source)
    assert (  #177 (line in Coconut source)
        (fmap)(_coconut.operator.itemgetter((0)), Q.minViewWithKey(q)) == Just((1, "cook"))  #178 (line in Coconut source)
        and Q.minView(Q.empty) == nothing)  #179 (line in Coconut source)
    assert fmap(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), q) == Q.fromList([(1, "COOK"), (2, "EAT"), (2, "WASH UP")])  #181 (line in Coconut source)
    assert (  #182 (line in Coconut source)
        (mappend)(Q.singleton(1, "x"), q) == Q.insert(1, "x", q)  #183 (line in Coconut source)
        and (mappend)(mempty, q) == q)  #184 (line in Coconut source)
    assert show(Q.singleton(1, "x")) == 'fromList [(1,"x")]' and Q.null(Q.empty)  #186 (line in Coconut source)
    entries = [(Random(i).randrange(20), i) for i in range(300)]  #187 (line in Coconut source)
    assert Q.fromList(entries).assocs() == sorted(entries, key=_coconut.operator.itemgetter((0)))  #188 (line in Coconut source)



composers = [  #191 (line in Coconut source)
    (I.Interval(1685, 1750), "Bach"),  #192 (line in Coconut source)
    (I.Interval(1685, 1759), "Handel"),  #193 (line in Coconut source)
    (I.Interval(1732, 1809), "Haydn"),  #194 (line in Coconut source)
    (I.Interval(1756, 1791), "Mozart"),  #195 (line in Coconut source)
    (I.Interval(1770, 1827), "Beethoven"),  #196 (line in Coconut source)
    (I.Interval(1782, 1840), "Paganini"),  #197 (line in Coconut source)
    (I.Interval(1797, 1828), "Schubert"),  #198 (line in Coconut source)
    (I.Interval(1803, 1869), "Berlioz"),  #199 (line in Coconut source)
    (I.Interval(1810, 1849), "Chopin"),  #200 (line in Coconut source)
    (I.Interval(1833, 1897), "Brahms"), (I.Interval(1838, 1875), "Bizet")]  #201 (line in Coconut source)


def names(found):  #205 (line in Coconut source)
    return [name for _, name in found]  #205 (line in Coconut source)



def test_interval_map():  #208 (line in Coconut source)
    m = I.fromList(composers)  #209 (line in Coconut source)
    assert reduce(lambda acc, item: I.insert(*item, acc), composers, I.empty) == m  #210 (line in Coconut source)
    assert names(I.search(1780, m)) == ["Haydn", "Mozart", "Beethoven"]  #211 (line in Coconut source)
    assert names(I.dominators(I.Interval(1800, 1820), m)) == [  #212 (line in Coconut source)
        "Beethoven", "Paganini", "Schubert"]  #213 (line in Coconut source)
    assert names(I.intersections(I.Interval(1755, 1760), m)) == [  #215 (line in Coconut source)
        "Handel", "Haydn", "Mozart"]  #216 (line in Coconut source)
    assert I.bounds(m) == Just(I.Interval(1685, 1897)) and I.bounds(I.empty) == nothing  #218 (line in Coconut source)
    assert (  #219 (line in Coconut source)
        I.leastView(m) == Just((composers[0], I.fromList(composers[1:])))  #220 (line in Coconut source)
        and I.leastView(I.empty) == nothing)  #221 (line in Coconut source)
    assert (list)((map)(list, I.splitAfter(1770, m))) == [  #223 (line in Coconut source)
        names(composers[:5]), names(composers[5:])]  #224 (line in Coconut source)
    assert I.insert(I.Interval(2, 1), "backwards", m) == m and I.point(3) == I.Interval(  #226 (line in Coconut source)
        3, 3)  #227 (line in Coconut source)
    assert I.low(I.Interval(1, 2)) == 1 and I.high(I.Interval(1, 2)) == 2  #229 (line in Coconut source)
    assert list(fmap(len, m)) == [len(name) for _, name in composers]  #230 (line in Coconut source)
    assert traverse(lambda name: Just(name) if name else nothing, m) == Just(m)  #231 (line in Coconut source)
    assert show(I.singleton(I.point(1), "x")) == 'fromList [(Interval 1 1,"x")]'  #232 (line in Coconut source)



def test_interval_map_laws():  #235 (line in Coconut source)
    rand = Random(0)  #236 (line in Coconut source)

    @_coconut_tco  #238 (line in Coconut source)
    def interval():  #238 (line in Coconut source)
        _coconut_where_low_0 = rand.randrange(60)  #239 (line in Coconut source)

        return _coconut_tail_call_of(I.Interval)(_coconut_where_low_0, _coconut_where_low_0 + rand.randrange(10))  #238 (line in Coconut source)


    entries = [(interval(), i) for i in range(200)]  #241 (line in Coconut source)
    m = I.fromList(entries)  #242 (line in Coconut source)
    ordered = sorted(entries, key=_coconut.operator.itemgetter((0)))  #243 (line in Coconut source)
    assert I.toList(m) == ordered  #244 (line in Coconut source)
    assert all(  #245 (line in Coconut source)
        (I.intersections(i, m) == [  #246 (line in Coconut source)
            (j, x) for j, x in ordered if j.low <= i.high and i.low <= j.high]  #247 (line in Coconut source)
        and I.dominators(i, m) == [  #249 (line in Coconut source)
            (j, x) for j, x in ordered if j.low <= i.low and i.high <= j.high]  #250 (line in Coconut source)
        for i, _ in entries[:50]))  #252 (line in Coconut source)
# (in a union, the first map's entries come before the second's for the same interval)
    assert (  #255 (line in Coconut source)
        I.toList(I.union_(I.fromList(entries[:100]), I.fromList(entries[100:])))  #256 (line in Coconut source)
        == ordered)  #257 (line in Coconut source)
    assert (mappend)(I.fromList(entries[:3]), I.empty) == I.fromList(entries[:3])  #259 (line in Coconut source)
