#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26a80f1a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_leancheck.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.LeanCheck."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import Either  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Maybe  #8 (line in Coconut source)
from prelude import Ordering  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import error  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.base.types import EQ  #20 (line in Coconut source)
from prelude.base.types import GT  #20 (line in Coconut source)
from prelude.base.types import LT  #20 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.Data.Int import Int  #22 (line in Coconut source)
from prelude.Data.Word import Word8  #23 (line in Coconut source)
from prelude.Data.List import nub  #24 (line in Coconut source)
from prelude.Data.List import union  #24 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #25 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.LeanCheck")  # NOQA (all of it is tested)  #26 (line in Coconut source)
from prelude.Test.LeanCheck import *  # NOQA (all of it is tested)  #26 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #26 (line in Coconut source)
from prelude.Test.LeanCheck import _coconut_op_U3e_U3c  #27 (line in Coconut source)
from prelude.Test.LeanCheck import _coconut_op_U3d_U3d_U3e  #27 (line in Coconut source)
from prelude.Test.LeanCheck import _coconut_op_U2b_U7c  #27 (line in Coconut source)
from prelude.Test.LeanCheck import Error  #28 (line in Coconut source)
from prelude.Test.LeanCheck.Error import _coconut_op_U3f_U3d_U3d_U3f  #29 (line in Coconut source)
from prelude.Test.LeanCheck.Error import _coconut_op_U21_U3d_U3d_U21  #29 (line in Coconut source)
from prelude.Test.LeanCheck.Function import areEqualFor  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import bindings  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import compareFor  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import explainedBindings  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import finite  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import funToList  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import funToListMaybe  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import showFunction  #30 (line in Coconut source)
from prelude.Test.LeanCheck.Function import showFunctionLine  #30 (line in Coconut source)
from prelude.Test.LeanCheck.IO import Exception_  #41 (line in Coconut source)
from prelude.Test.LeanCheck.IO import Falsified  #41 (line in Coconut source)
from prelude.Test.LeanCheck.IO import OK  #41 (line in Coconut source)
from prelude.Test.LeanCheck.IO import resultOf  #41 (line in Coconut source)
from prelude.Test.LeanCheck.IO import showResult  #41 (line in Coconut source)
from prelude.Test.LeanCheck.Stats import classify  #42 (line in Coconut source)
from prelude.Test.LeanCheck.Stats import classifyOn  #42 (line in Coconut source)
from prelude.Test.LeanCheck.Stats import classStats  #42 (line in Coconut source)
from prelude.Test.LeanCheck.Stats import classStatsT  #42 (line in Coconut source)
from prelude.Test.LeanCheck.Stats import conditionStats  #42 (line in Coconut source)
from prelude.Test.LeanCheck.Stats import conditionStatsT  #42 (line in Coconut source)
from prelude.Test.LeanCheck.Stats import countsOn  #42 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import bagChoices  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import choices  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import discardLaterT  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import discardT  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import distinctPairs  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import mapMaybeT  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import maybeCons0  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import maybeCons2  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import nubT  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import setChoices  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import showTiers  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import unorderedDistinctPairs  #51 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import unorderedPairs  #51 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Test.LeanCheck.Utils")  # NOQA (all of it is tested)  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils import *  # NOQA (all of it is tested)  #66 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #66 (line in Coconut source)
from prelude.Test.LeanCheck.Utils import _coconut_op_U3d_U3d_U3d  #67 (line in Coconut source)
from prelude.Test.LeanCheck.Utils import _coconut_op_U3d_U3d_U3d_U3d  #67 (line in Coconut source)
from prelude.Test.LeanCheck.Utils import _coconut_op_U26_U26_U26  #67 (line in Coconut source)
from prelude.Test.LeanCheck.Utils import _coconut_op_U7c_U7c_U7c  #67 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Char  #73 (line in Coconut source)
from prelude.tests.helpers import raised  #74 (line in Coconut source)


def first(n: int, tp: T.Any) -> T.List[T.Any]:  #77 (line in Coconut source)
    return [*_coconut_iter_getitem(list_(tp), _coconut.slice(None, n)),]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #77 (line in Coconut source)


def tier_list(n: int, xss: T.Any) -> T.List[T.Any]:  #80 (line in Coconut source)
    return [*_coconut_iter_getitem(iter(asTiers(xss)), _coconut.slice(None, n)),]  #80 (line in Coconut source)


#: [[0], [1], [2], …]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tier_list)  #80 (line in Coconut source)


nats = toTiers(count())  #84 (line in Coconut source)


# Values:


def test_numbers():  #90 (line in Coconut source)
    assert first(9, int) == [0, 1, -1, 2, -2, 3, -3, 4, -4]  #91 (line in Coconut source)
    assert first(10, float) == [  #92 (line in Coconut source)
        0,  #93 (line in Coconut source)
        1,  #94 (line in Coconut source)
        -1,  #95 (line in Coconut source)
        0.5,  #96 (line in Coconut source)
        -0.5,  #97 (line in Coconut source)
        2,  #98 (line in Coconut source)
        float("inf"),  #99 (line in Coconut source)
        -float("inf"),  #100 (line in Coconut source)
        -2,  #101 (line in Coconut source)
        1 / 3]  #102 (line in Coconut source)
    assert first(8, Fraction) == [  #104 (line in Coconut source)
        0, 1, -1, Fraction(1, 2), Fraction(-1, 2), 2, -2, Fraction(1, 3)]  #105 (line in Coconut source)
    assert first(4, Natural) == [0, 1, 2, 3]  #107 (line in Coconut source)
    assert first(4, complex) == [0, 1j, 1, -1j]  #108 (line in Coconut source)
    assert len(first(1000, Word8)) == 256  #109 (line in Coconut source)
    assert sorted(list_(Int3)) == [-4, -3, -2, -1, 0, 1, 2, 3]  #110 (line in Coconut source)
    assert len({*first(500, Fraction)}) == 500  #111 (line in Coconut source)



def test_simple_types():  #114 (line in Coconut source)
    assert first(3, bool) == [False, True]  #115 (line in Coconut source)
    assert first(2, type(None)) == [None,]  #116 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #117 (line in Coconut source)
    assert first(6, _coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_0]) == [None, 0, 1, -1, 2, -2]  #117 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Union[int, bool])  #118 (line in Coconut source)
    assert first(5, _coconut.Annotated['(_coconut.typing.Union[int, bool])', _coconut_type_expr_1]) == [0, False, True, 1, -1]  #118 (line in Coconut source)
    assert first(9, T.Literal["a", "b"]) == ["a", "b"]  #119 (line in Coconut source)
    assert first(5, Char) == ["a", " ", "b", "A", "c"]  #120 (line in Coconut source)
    assert len(first(200, Char)) == 97  #121 (line in Coconut source)
    assert first(6, str) == ["", "a", "aa", " ", "aaa", "a "]  #122 (line in Coconut source)
    assert first(3, Ordering) == [LT(), EQ(), GT()]  #123 (line in Coconut source)
    assert first(4, bytes) == [b"", b"\0", b"\0\0", b"\1"]  #124 (line in Coconut source)



def test_containers():  #127 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and T.List[int]  #128 (line in Coconut source)
    assert first(6, _coconut.Annotated['T.List[int]', _coconut_type_expr_2]) == [[], [0,], [0, 0], [1,], [0, 0, 0], [0, 1]]  #128 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, bool])  #129 (line in Coconut source)
    assert first(4, _coconut.Annotated['(_coconut.tuple[int, bool])', _coconut_type_expr_3]) == [(0, False), (0, True), (1, False), (1, True)]  #129 (line in Coconut source)
    assert first(3, T.Tuple[int, ...]) == [(), (0,), (0, 0)]  #130 (line in Coconut source)
    assert first(5, T.FrozenSet[int]) == [_coconut.frozenset(), _coconut.frozenset([0]), _coconut.frozenset([1]), _coconut.frozenset([0, 1]), _coconut.frozenset([-1])]  #131 (line in Coconut source)
    assert first(4, T.Dict[int, bool]) == [{}, {0: False}, {0: True}, {1: False}]  #132 (line in Coconut source)
    assert first(4, Maybe[int]) == [nothing, Just(0), Just(1), Just(-1)]  #133 (line in Coconut source)
    assert first(5, Either[int, bool]) == [  #134 (line in Coconut source)
        Left(0),  #135 (line in Coconut source)
        Right(False),  #136 (line in Coconut source)
        Right(True),  #137 (line in Coconut source)
        Left(1),  #138 (line in Coconut source)
        Left(-1)]  #139 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, (_coconut.typing.Tuple[int, int])])  #141 (line in Coconut source)
    assert first(4, _coconut.Annotated['(_coconut.tuple[int, (_coconut.tuple[int, int])])', _coconut_type_expr_4]) == [  #141 (line in Coconut source)
        (0, (0, 0)),  #142 (line in Coconut source)
        (0, (0, 1)),  #143 (line in Coconut source)
        (0, (1, 0)),  #144 (line in Coconut source)
        (1, (0, 0))]  #145 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    class _coconut_type_first_Tree(_coconut.type_first['Tree']): pass  # pyright: ignore[reportMissingTypeArgument]  #149 (line in Coconut source)
class _coconut_union_Tree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]], ...]]'  #149 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]]]'  #149 (line in Coconut source)
    else:  #149 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Node')  #149 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Tree = _coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #149 (line in Coconut source)
class Leaf(_coconut_union_Tree[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ()  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)

if TYPE_CHECKING:  #151 (line in Coconut source)
    class _coconut_data_tuple_Node(_coconut.typing.Tuple['Tree[_coconut_typevar_A_0]', '_coconut_typevar_A_0', 'Tree[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
        pass  #151 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut_type_first_Tree, _coconut_data_tuple_Node[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
        __match_args__ = ('left', 'x', 'right')  #151 (line in Coconut source)
        def __new__(cls, left: 'Tree[_coconut_typevar_A_0]', x: '_coconut_typevar_A_0', right: 'Tree[_coconut_typevar_A_0]'):  #151 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def left(self) -> 'Tree[_coconut_typevar_A_0]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def right(self) -> 'Tree[_coconut_typevar_A_0]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.NamedTuple("Node", [("left", 'Tree[_coconut_typevar_A_0]'), ("x", '_coconut_typevar_A_0'), ("right", 'Tree[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
        __slots__ = ()  #151 (line in Coconut source)
class Node(_coconut_union_Tree[_coconut_typevar_A_0], _coconut_data_fields_Node[_coconut_typevar_A_0], _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('left', 'x', 'right')  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        left: Tree[_coconut_typevar_A_0]  #151 (line in Coconut source)
        x: _coconut_typevar_A_0  #151 (line in Coconut source)
        right: Tree[_coconut_typevar_A_0]  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, x, right,) = _coconut.data_field_getters(3)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'x', 'right'))  #151 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    _coconut_never_type_Tree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Node[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #149 (line in Coconut source)
    Tree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Tree, Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]]  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Node)  #149 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #149 (line in Coconut source)
    Tree = _coconut_union_Tree  #149 (line in Coconut source)

class _coconut_union_Arithmetic(_coconut.union_base):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Val], _coconut.typing.Type[Add]], ...]]'  #154 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Arithmetic]]'  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        _coconut_union_variants = ('Val', 'Add')  #154 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Arithmetic = _coconut.class_named(_coconut_py_str('Arithmetic'))(_coconut_union_Arithmetic)  #154 (line in Coconut source)
class Val(_coconut_union_Arithmetic, _coconut.NamedTuple("Val", [("n", 'int')]), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('n',)  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        n: int  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #155 (line in Coconut source)
class Add(_coconut_union_Arithmetic, _coconut.NamedTuple("Add", [("x", 'Arithmetic'), ("y", 'Arithmetic')]), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('x', 'y')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        x: Arithmetic  #156 (line in Coconut source)
        y: Arithmetic  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #156 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    Arithmetic: _coconut.typing.TypeAlias = Val | Add  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    _coconut_union_Arithmetic.__union_variants__ = (Val, Add)  #154 (line in Coconut source)
    _coconut_union_Arithmetic.__union__ = _coconut_union_Arithmetic  #154 (line in Coconut source)
    Arithmetic = _coconut_union_Arithmetic  #154 (line in Coconut source)

class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('x', 'y')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        x: int  #159 (line in Coconut source)
        y: int  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #159 (line in Coconut source)


class Even(_coconut.NamedTuple("Even", [("n", 'int')])):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('n',)  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        n: int  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)

    @staticmethod  #163 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def __tiers__() -> Tiered[Even]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(mapT)(lambda n: Even(2 * n), tiers(int))  #164 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #164 (line in Coconut source)

def test_data_types():  #167 (line in Coconut source)
    assert first(4, Tree[bool]) == [  #168 (line in Coconut source)
        Leaf(),  #169 (line in Coconut source)
        Node(Leaf(), False, Leaf()),  #170 (line in Coconut source)
        Node(Leaf(), True, Leaf()),  #171 (line in Coconut source)
        Node(Leaf(), False, Node(Leaf(), False, Leaf()))]  #172 (line in Coconut source)
    # the numbers of binary trees with each number of nodes, of which each is one of two
    assert (tuple)((fmap)(len, _coconut_iter_getitem(((iter)(tiers(Tree[bool]))), (_coconut.slice(None, 6))))) == (  #175 (line in Coconut source)
        1,  #176 (line in Coconut source)
        2,  #177 (line in Coconut source)
        8,  #178 (line in Coconut source)
        40,  #179 (line in Coconut source)
        224,  #180 (line in Coconut source)
        1344)  #181 (line in Coconut source)
    # without a constructor that has no fields, those that aren't recursive come first
    assert first(4, Arithmetic) == [Val(0), Val(1), Add(Val(0), Val(0)), Val(-1)]  #184 (line in Coconut source)
    assert first(3, Point) == [Point(0, 0), Point(0, 1), Point(1, 0)]  #185 (line in Coconut source)
    assert first(3, Even) == [Even(0), Even(2), Even(-2)]  #186 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Even]  #187 (line in Coconut source)
    assert first(2, _coconut.Annotated['_coconut.typing.Sequence[Even]', _coconut_type_expr_5]) == [[], [Even(0),]]  #187 (line in Coconut source)



def test_unknown_types():  #190 (line in Coconut source)
    with pytest.raises(TypeError, match="Listable"):  #191 (line in Coconut source)
        first(1, object)  #192 (line in Coconut source)


# Tiers:



def test_tiers_of_tiers():  #198 (line in Coconut source)
    assert tier_list(3, (_coconut_op_U3e_U3c)(nats, nats)) == [  #199 (line in Coconut source)
        [(0, 0),],  #200 (line in Coconut source)
        [(0, 1), (1, 0)],  #201 (line in Coconut source)
        [(0, 2), (1, 1), (2, 0)]]  #202 (line in Coconut source)
    assert tier_list(9, (_coconut_op_U3e_U3c)([[1,], [2,]], [["a",], [], ["b",]])) == [  #204 (line in Coconut source)
        [(1, "a"),], [(2, "a"),], [(1, "b"),], [(2, "b"),]]  #205 (line in Coconut source)
    assert tier_list(9, (_coconut_op_U3e_U3c)(asTiers([]), nats)) == [] == tier_list(9, (_coconut_op_U3e_U3c)(nats, asTiers([])))  #207 (line in Coconut source)
    assert tier_list(9, asTiers([[1,], [2,]]) | [[3,], [4,], [5,]]) == [[1, 3], [2, 4], [5,]]  #208 (line in Coconut source)
    assert tier_list(9, alternate([[1, 2, 3],], [[4, 5], [6,]])) == [[1, 4, 2, 5, 3], [6,]]  #209 (line in Coconut source)
    assert tier_list(9, delay([[1,],])) == [[], [1,]]  #210 (line in Coconut source)
    assert tier_list(9, reset([[], [], [1,], [], [2,]])) == [[1,], [], [2,]]  #211 (line in Coconut source)
    assert tier_list(9, ofWeight([[], [1,], [2,]], 2)) == [[], [], [1,], [2,]]  #212 (line in Coconut source)
    assert tier_list(9, normalizeT([[1,], [], [2,], [], []])) == [[1,], [], [2,]]  #213 (line in Coconut source)
    assert tier_list(4, suchThat(tiers(int), (lambda n: n % 2 == 1))) == [[], [1,], [-1,], []]  #214 (line in Coconut source)
    assert tier_list(3, productWith((_coconut.operator.add), nats, nats)) == [[0,], [1, 1], [2, 2, 2]]  #215 (line in Coconut source)



def test_tiered_is_a_monad():  #218 (line in Coconut source)
    found = (bind)(tiers(int), (lambda n: cons0(n) | delay(cons0(-n))))  #219 (line in Coconut source)
    assert tier_list(3, found) == [[0,], [0, 1], [-1, -1]]  #220 (line in Coconut source)
    assert tier_list(2, (fmap)(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()), tiers(int))) == [[1,], [2,]]  #221 (line in Coconut source)
    assert tiers(int)[3] == [2,]  #222 (line in Coconut source)
    assert (isinstance)(raised(lambda: tiers(bool)[1]), IndexError)  #223 (line in Coconut source)
    assert repr(tiers(bool)) == "<Tiered [[False, True]]>"  #224 (line in Coconut source)



def test_lists_of():  #227 (line in Coconut source)
    assert tier_list(4, listsOf([["x",], ["y",]])) == [[[],]  #228 (line in Coconut source)
        , [["x",],], [["x", "x"], ["y",]], [["x", "x", "x"], ["x", "y"], ["y", "x"]]]  #229 (line in Coconut source)
    assert tier_list(5, noDupListsOf(nats)) == [  #231 (line in Coconut source)
        [[],], [[0,],], [[1,],], [[0, 1], [1, 0], [2,]], [[0, 2], [2, 0], [3,]]]  #232 (line in Coconut source)
    assert tier_list(5, bagsOf(nats)) == [  #234 (line in Coconut source)
        [[],], [[0,],], [[0, 0], [1,]], [[0, 0, 0], [0, 1], [2,]],  #235 (line in Coconut source)
        [[0, 0, 0, 0], [0, 0, 1], [0, 2], [1, 1], [3,]]]  #236 (line in Coconut source)
    assert tier_list(7, setsOf(nats)) == [  #238 (line in Coconut source)
        [[],], [[0,],], [[1,],], [[0, 1], [2,]], [[0, 2], [3,]], [[0, 3], [1, 2], [4,]],  #239 (line in Coconut source)
        [[0, 1, 2], [0, 4], [1, 3], [5,]]]  #240 (line in Coconut source)
    assert tier_list(9, setsOf([[False, True],])) == [[[],], [[False,], [True,]], [[False, True],]]  #242 (line in Coconut source)
    assert tier_list(2, listsOfLength(3, nats)) == [  #247 (line in Coconut source)
        [[0, 0, 0],], [[0, 0, 1], [0, 1, 0], [1, 0, 0]]]  #248 (line in Coconut source)



def test_choices():  #252 (line in Coconut source)
    shown = (  #253 (line in Coconut source)
        lambda xss: [[(x, tier_list(5, rest)) for x, rest in tier] for tier in asTiers(xss)])  #254 (line in Coconut source)
    assert shown(choices([[False, True],])) == [[(False, [[True,],]), (True, [[False,],])],]  #256 (line in Coconut source)
    assert shown(choices([[1,], [2,], [3,]])) == [  #257 (line in Coconut source)
        [(1, [[], [2,], [3,]]),], [(2, [[1,], [], [3,]]),], [(3, [[1,], [2,]]),]]  #258 (line in Coconut source)
    assert shown(bagChoices([[False, True],])) == [  #260 (line in Coconut source)
        [(False, [[False, True],]), (True, [[True,],])],]  #261 (line in Coconut source)
    assert shown(setChoices([[1,], [2,], [3,]])) == [  #263 (line in Coconut source)
        [(1, [[], [2,], [3,]]),], [(2, [[], [], [3,]]),], [(3, []),]]  #264 (line in Coconut source)



def test_pairs():  #268 (line in Coconut source)
    assert tier_list(3, distinctPairs(nats)) == [[], [(0, 1), (1, 0)], [(0, 2), (2, 0)]]  #269 (line in Coconut source)
    assert tier_list(3, unorderedPairs(nats)) == [[(0, 0),], [(0, 1),], [(0, 2), (1, 1)]]  #270 (line in Coconut source)
    assert tier_list(4, unorderedDistinctPairs(nats)) == [  #271 (line in Coconut source)
        [], [(0, 1),], [(0, 2),], [(0, 3), (1, 2)]]  #272 (line in Coconut source)



def test_deleting():  #276 (line in Coconut source)
    assert tier_list(9, deleteT(2, [[1, 2], [2, 3]])) == [[1,], [2, 3]]  #277 (line in Coconut source)
    assert tier_list(9, deleteT(7, [[1, 2], [2, 3]])) == [[1, 2], [2, 3]]  #278 (line in Coconut source)
    assert tier_list(9, discardT((lambda n: n % 2 == 1), [[1,], [2, 3], [4,]])) == [[], [2,], [4,]]  #279 (line in Coconut source)
    assert tier_list(5, discardLaterT((_coconut.operator.gt), tiers(int))) == [[0,], [], [-1,], [], [-2,]]  #284 (line in Coconut source)
    assert tier_list(3, nubT([[0,], [-1, 0, 1], [-2, -1, 0, 1, 2]])) == [  #285 (line in Coconut source)
        [0,],  #286 (line in Coconut source)
        [-1, 1],  #287 (line in Coconut source)
        [-2, 2]]  #288 (line in Coconut source)
    assert tier_list(3, mapMaybeT((lambda n: Just(-n) if n else nothing), nats)) == [[],  #290 (line in Coconut source)
        [-1,], [-2,]]  #292 (line in Coconut source)



def test_constructors():  #297 (line in Coconut source)
    fraction = (lambda n, d: Just((n, d)) if d else nothing)  #298 (line in Coconut source)
    assert tier_list(3, maybeCons2(fraction, int, int)) == [[], [], [(0, 1),]]  #299 (line in Coconut source)
    assert tier_list(2, maybeCons0(Just(1))) == [[1,],]  #300 (line in Coconut source)
    assert tier_list(2, maybeCons0(nothing)) == []  #301 (line in Coconut source)
    assert tier_list(3, setCons(tuple, bool)) == [[(),],  #302 (line in Coconut source)
        [(False,), (True,)],  #304 (line in Coconut source)
        [(False, True),]]  #305 (line in Coconut source)
    assert tier_list(3, bagCons(tuple, bool))[2] == [  #307 (line in Coconut source)
        (False, False),  #308 (line in Coconut source)
        (False, True),  #309 (line in Coconut source)
        (True, True)]  #310 (line in Coconut source)
    assert tier_list(3, mapCons(dict, bool, type(None)))[2] == [  #312 (line in Coconut source)
        {False: None, True: None},]  #313 (line in Coconut source)
    assert tier_list(2, noDupListCons(len, int)) == [[0,], [1,]]  #315 (line in Coconut source)
    assert tier_list(9, product3With((lambda x, y, z: x + y + z), [[1,],], [[2,],], [[3,],])) == [[6,],]  #316 (line in Coconut source)
    assert (  #319 (line in Coconut source)
        tier_list(  #320 (line in Coconut source)
            9,  #321 (line in Coconut source)
            _coconut_iter_getitem(((iter)(  #324 (line in Coconut source)
            productMaybeWith(  #322 (line in Coconut source)
                (lambda x, y: Just(x) if x == y else nothing), nats, [[0,],]))), (_coconut.slice(None, 2)))) == [[0,], []])  #323 (line in Coconut source)



def test_show_tiers():  #330 (line in Coconut source)
    assert showTiers(3, tiers(int)) == "[ [0]\n, [1]\n, [-1]\n, ...\n]"  #331 (line in Coconut source)
    assert showTiers(3, tiers(bool)) == "[ [ False\n  , True\n  ]\n]"  #332 (line in Coconut source)
    assert showTiers(3, asTiers([])) == "[]"  #333 (line in Coconut source)



def test_printing_tiers(capsys: T.Any):  #336 (line in Coconut source)
    unIO(printTiers(1, tiers(int)))  #337 (line in Coconut source)
    assert capsys.readouterr().out == "[ [0]\n, ...\n]\n"  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_printing_tiers)  #336 (line in Coconut source)


def test_interleaving():  #341 (line in Coconut source)
    assert [*((_coconut_op_U2b_U7c)([1, 2, 3], [0, 0])),] == [1, 0, 2, 0, 3]  #342 (line in Coconut source)
    assert [*((_coconut_op_U2b_U7c)([None,], [1, None])),] == [None, 1, None]  #343 (line in Coconut source)


# Properties:



def test_holds():  #349 (line in Coconut source)
    def _coconut_lambda_0(xs: T.List[int]):  #350 (line in Coconut source)
        return len(sorted(xs)) == len(xs)  #350 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T, "int": lambda: int})  #350 (line in Coconut source)



    assert holds(1000, _coconut_lambda_0)  #350 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #351 (line in Coconut source)
        return x == x + 1  #351 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #351 (line in Coconut source)



    assert fails(1000, _coconut_lambda_1)  #351 (line in Coconut source)
    def _coconut_lambda_2(x: int):  #352 (line in Coconut source)
        return x > 10  #352 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #352 (line in Coconut source)



    assert exists(1000, _coconut_lambda_2)  #352 (line in Coconut source)
    def _coconut_lambda_3(x: int):  #353 (line in Coconut source)
        return x > 10  #353 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"int": lambda: int})  #353 (line in Coconut source)



    assert not exists(10, _coconut_lambda_3)  #353 (line in Coconut source)
    assert holds(1, True) and fails(1, False)  #354 (line in Coconut source)
    def _coconut_lambda_4(x: int):  #355 (line in Coconut source)
        def _coconut_lambda_5(y: bool):  #355 (line in Coconut source)
            return (x, y) == (x, y)  #355 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"bool": lambda: bool})  #355 (line in Coconut source)




        return _coconut_lambda_5  #355 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"int": lambda: int})  #355 (line in Coconut source)



    assert holds(100, _coconut_lambda_4)  #355 (line in Coconut source)



def test_counterexamples():  #358 (line in Coconut source)
    def _coconut_lambda_6(xs: T.List[int]):  #359 (line in Coconut source)
        return list(nub(xs)) == xs  #359 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"T": lambda: T, "int": lambda: int})  #359 (line in Coconut source)



    unique = _coconut_lambda_6  #359 (line in Coconut source)
    assert counterExamples(12, unique) == [  #360 (line in Coconut source)
        ["[0,0]",], ["[0,0,0]",], ["[0,0,0,0]",], ["[0,0,1]",], ["[0,1,0]",]]  #361 (line in Coconut source)
    assert counterExample(100, unique) == Just(["[0,0]",])  #363 (line in Coconut source)
    assert counterExample(2, unique) == nothing  #364 (line in Coconut source)
    divides = (lambda x: 1 < x < 77 and 77 % x == 0)  #365 (line in Coconut source)
    assert witnesses(1000, divides) == [["7",], ["11",]]  #366 (line in Coconut source)
    assert witness(1000, divides) == Just(["7",])  #367 (line in Coconut source)
    assert witness(5, divides) == nothing  #368 (line in Coconut source)
    def _coconut_lambda_7(x: int, y: int):  #369 (line in Coconut source)
        return x < y  #369 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"int": lambda: int})  #369 (line in Coconut source)



    assert [*_coconut_iter_getitem(results(_coconut_lambda_7), _coconut.slice(None, 6)),] == [  #369 (line in Coconut source)
        (["0", "0"], False), (["0", "1"], True), (["1", "0"], False),  #370 (line in Coconut source)
        (["0", "(-1)"], False), (["1", "1"], False), (["(-1)", "0"], True)]  #371 (line in Coconut source)



def test_curried_properties():  #375 (line in Coconut source)
    def _coconut_lambda_8(x: int):  #376 (line in Coconut source)
        def _coconut_lambda_9(y: int):  #376 (line in Coconut source)
            return x < y  #376 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"int": lambda: int})  #376 (line in Coconut source)




        return _coconut_lambda_9  #376 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"int": lambda: int})  #376 (line in Coconut source)



    prop = _coconut_lambda_8  #376 (line in Coconut source)
    def _coconut_lambda_10(x: int, y: int):  #377 (line in Coconut source)
        return x < y  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None, lambda: {"int": lambda: int})  #377 (line in Coconut source)



    assert [*_coconut_iter_getitem(results(prop), _coconut.slice(None, 20)),] == [*_coconut_iter_getitem(results(_coconut_lambda_10), _coconut.slice(None, 20)),]  #377 (line in Coconut source)



def test_implication():  #380 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    def _coconut_lambda_11(n: int):  #381 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3e))((n != 0), (lambda: 10 // n * n + 10 % n == 10))  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"int": lambda: int})  #381 (line in Coconut source)



    assert holds(200, _coconut_lambda_11)  #381 (line in Coconut source)
    assert not ((_coconut_op_U3d_U3d_U3e)(True, False)) and ((_coconut_op_U3d_U3d_U3e)(False, False)) and ((_coconut_op_U3d_U3d_U3e)(True, True))  #382 (line in Coconut source)



def test_typed():  #385 (line in Coconut source)
    assert holds(200, isCommutative((_coconut.operator.add)))  #386 (line in Coconut source)
    assert counterExample(200, typed(isCommutative((_coconut.operator.add)), str)) == Just(['"a"', '" "'])  #387 (line in Coconut source)
    assert holds(200, typed(isAssociative((_coconut.operator.add)), str))  #388 (line in Coconut source)
    # the last type is for the rest
    assert counterExample(200, typed((lambda n, x, y: x == y), int, bool)) == Just(  #390 (line in Coconut source)
        ["0", "False", "True"])  #391 (line in Coconut source)



def output(action: T.Any, capsys: T.Any) -> str:  #395 (line in Coconut source)
    unIO(action)  #396 (line in Coconut source)
    return capsys.readouterr().out  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(output)  #395 (line in Coconut source)


def test_check(capsys: T.Any):  #400 (line in Coconut source)
    def _coconut_lambda_12(xs: T.List[int], ys: T.List[int]):  #402 (line in Coconut source)
        return union(xs, ys) == union(ys, xs)  #402 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None,  #401 (line in Coconut source)
        lambda: {"T": lambda: T, "int": lambda: int})  #402 (line in Coconut source)



    assert output(check(_coconut_lambda_12)  #401 (line in Coconut source)
        , capsys) == "*** Failed! Falsifiable (after 4 tests):\n[] [0,0]\n"  #403 (line in Coconut source)
    def _coconut_lambda_13(x: int):  #404 (line in Coconut source)
        return x == x  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_13, None, lambda: {"int": lambda: int})  #404 (line in Coconut source)



    assert output(check(_coconut_lambda_13), capsys) == "+++ OK, passed 200 tests.\n"  #404 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    def _coconut_lambda_14(c: Lower):  #405 (line in Coconut source)
        return _coconut_tail_call_of(c.islower)()  #405 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14, None, lambda: {"Lower": lambda: Lower})  #405 (line in Coconut source)



    assert output(check(_coconut_lambda_14), capsys) == (  #405 (line in Coconut source)
        "+++ OK, passed 26 tests (exhausted).\n")  #406 (line in Coconut source)
    def _coconut_lambda_15(x: int):  #409 (line in Coconut source)
        return x < 2  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15, None,  #408 (line in Coconut source)
        lambda: {"int": lambda: int})  #409 (line in Coconut source)



    assert (  #408 (line in Coconut source)
        output(checkFor(3, _coconut_lambda_15), capsys) == "+++ OK, passed 3 tests.\n")  #409 (line in Coconut source)
    def _coconut_lambda_16(x: int):  #411 (line in Coconut source)
        return x != 0 or int("z") == 1  #411 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16, None, lambda: {"int": lambda: int})  #411 (line in Coconut source)



    assert output(check(_coconut_lambda_16), capsys) == (  #411 (line in Coconut source)
        "*** Failed! Exception 'ValueError: invalid literal for int() with base 10: 'z'' "  #412 (line in Coconut source)
        + "(after 1 tests):\n0\n")  #413 (line in Coconut source)
    assert unIO(checkResult(True)) is True  #415 (line in Coconut source)
    assert unIO(checkResultFor(5, False)) is False  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_check)  #400 (line in Coconut source)


def test_results():  #419 (line in Coconut source)
    assert resultOf(9, True) == OK(1)  #420 (line in Coconut source)
    def _coconut_lambda_17(x: int):  #421 (line in Coconut source)
        return x < 2  #421 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_17, None, lambda: {"int": lambda: int})  #421 (line in Coconut source)



    assert resultOf(9, _coconut_lambda_17) == Falsified(4, ["2",])  #421 (line in Coconut source)
    assert showResult(1, resultOf(1, True)) == "+++ OK, passed 1 tests."  #422 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def _coconut_lambda_18(x: int):  #423 (line in Coconut source)
        return _coconut_tail_call_of(error)("no")  #423 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_18, None, lambda: {"int": lambda: int})  #423 (line in Coconut source)

    # a test that isn't reached isn't run

    assert (isinstance)(resultOf(9, _coconut_lambda_18), Exception_)  #423 (line in Coconut source)

    @_coconut_tco  #425 (line in Coconut source)
    def _coconut_lambda_19(x: int):  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            return x != 2 or error("unreachable")  #425 (line in Coconut source)
        else:  #425 (line in Coconut source)
            _coconut_tail_operand_0 = x != 2  #425 (line in Coconut source)
            if _coconut_tail_operand_0:  #425 (line in Coconut source)
                return _coconut_tail_operand_0  #425 (line in Coconut source)
            return _coconut_tail_call_of(error)("unreachable")  #425 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_19, None, lambda: {"int": lambda: int})  #425 (line in Coconut source)



    assert resultOf(3, _coconut_lambda_19) == OK(3)  #425 (line in Coconut source)
    assertHolds(100, isCommutative((_coconut.operator.mul)))  #426 (line in Coconut source)
    with pytest.raises(AssertionError, match="after 2 tests"):  #427 (line in Coconut source)
        assertHolds(100, isCommutative((_coconut_minus)))  #428 (line in Coconut source)


# Functions:



def test_functions_are_listed():  #434 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #435 (line in Coconut source)
    assert [showFunctionLine(3, f) for f in first(9, _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_6])] == [  #435 (line in Coconut source)
        "\\_ -> False",  #436 (line in Coconut source)
        "\\x -> case x of False -> False; True -> True",  #437 (line in Coconut source)
        "\\x -> case x of False -> True; True -> False",  #438 (line in Coconut source)
        "\\_ -> True"]  #439 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #441 (line in Coconut source)
    assert (  #441 (line in Coconut source)
        [f(True, False) for f in first(99, _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_7])].count(True) == 8)  #442 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #444 (line in Coconut source)
    assert len(first(99, _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_8])) == 16  #444 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], bool]  #445 (line in Coconut source)
    assert (  #445 (line in Coconut source)
        show(first(3, _coconut.Annotated['_coconut.typing.Callable[[int], bool]', _coconut_type_expr_9])[2])  #446 (line in Coconut source)
        == "\\x -> case x of\n      0 -> True\n      _ -> False\n")  #447 (line in Coconut source)
    assert finite(tiers(bool)) and not finite(tiers(int))  #449 (line in Coconut source)



def test_functions_are_different():  #452 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #453 (line in Coconut source)
    shown = [showFunctionLine(8, f) for f in first(300, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_10])]  #453 (line in Coconut source)
    assert len({*shown}) == 300  #454 (line in Coconut source)



def test_functions_as_arguments(capsys: T.Any):  #457 (line in Coconut source)
    def _coconut_lambda_20(f: _coconut.typing.Callable[[int], int], p: _coconut.typing.Callable[[int], bool], xs: T.List[int]):  #459 (line in Coconut source)
        return [x for x in map(f, xs) if p(x)] == [f(x) for x in xs if p(x)]  #460 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_20, None,  #458 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "bool": lambda: bool, "T": lambda: T})  #459 (line in Coconut source)



    assert output(check(_coconut_lambda_20)  #458 (line in Coconut source)
        , capsys) == (  #461 (line in Coconut source)
        "*** Failed! Falsifiable (after 36 tests):\n"  #462 (line in Coconut source)
        + "\\_ -> 0\n\\x -> case x of\n      0 -> True\n      _ -> False\n[1]\n\n")  #463 (line in Coconut source)
    def _coconut_lambda_21(f: _coconut.typing.Callable[[int, int], int], z: int, xs: T.List[int]):  #466 (line in Coconut source)
        return reduce(f, xs, z) == reduce(lambda acc, x: f(x, acc), reversed(xs), z)  #467 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_21, None,  #465 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T})  #466 (line in Coconut source)



    assert counterExample(200, (  #465 (line in Coconut source)
        _coconut_lambda_21)) == Just(["\\x _ -> case x of\n        0 -> 1\n        _ -> 0\n", "0", "[0,0]"])  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_as_arguments)  #457 (line in Coconut source)


def test_showing_functions():  #471 (line in Coconut source)
    def _coconut_lambda_22(x: bool, y: bool):  #472 (line in Coconut source)
        return x and y  #472 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_22, None, lambda: {"bool": lambda: bool})  #472 (line in Coconut source)



    conjunction = _coconut_lambda_22  #472 (line in Coconut source)
    def _coconut_lambda_23(x: int):  #473 (line in Coconut source)
        return x  #473 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_23, None, lambda: {"int": lambda: int})  #473 (line in Coconut source)



    same = _coconut_lambda_23  #473 (line in Coconut source)
    assert showFunction(3, same) == (  #474 (line in Coconut source)
        "\\x -> case x of\n      0 -> 0\n      1 -> 1\n      -1 -> -1\n      ...\n")  #475 (line in Coconut source)
    assert showFunction(4, conjunction) == (  #477 (line in Coconut source)
        "\\x y -> case (x,y) of\n        (True,True) -> True\n        _ -> False\n")  #478 (line in Coconut source)
    assert showFunctionLine(3, same) == "\\x -> case x of 0 -> 0; 1 -> 1; -1 -> -1; ..."  #480 (line in Coconut source)
    assert (  #481 (line in Coconut source)
        showFunctionLine(3, conjunction)  #482 (line in Coconut source)
        == "\\x y -> case (x,y) of (True,True) -> True; _ -> False")  #483 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def _coconut_lambda_24(x: int):  #485 (line in Coconut source)
        return _coconut_tail_call_of(error)("no")  #485 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_24, None, lambda: {"int": lambda: int})  #485 (line in Coconut source)



    assert showFunctionLine(3, _coconut_lambda_24) == "\\_ -> undefined"  #485 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    def _coconut_lambda_25(x: bool):  #487 (line in Coconut source)
        if x:  #487 (line in Coconut source)
            return 1  #487 (line in Coconut source)
        return _coconut_tail_call_of(error)("no")  #487 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_25, None,  #486 (line in Coconut source)
        lambda: {"bool": lambda: bool})  #487 (line in Coconut source)



    assert (  #486 (line in Coconut source)
        showFunctionLine(3, _coconut_lambda_25)  #487 (line in Coconut source)
        == "\\x -> case x of True -> 1")  #488 (line in Coconut source)
    assert showFunctionLine(3, True) == "True"  #490 (line in Coconut source)
    def _coconut_lambda_26(x: bool):  #491 (line in Coconut source)
        def _coconut_lambda_27(y: bool):  #491 (line in Coconut source)
            return x or y  #491 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_27, None, lambda: {"bool": lambda: bool})  #491 (line in Coconut source)




        return _coconut_lambda_27  #491 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_26, None, lambda: {"bool": lambda: bool})  #491 (line in Coconut source)



    assert showFunctionLine(4, _coconut_lambda_26) == (  #491 (line in Coconut source)
        "\\x y -> case (x,y) of (False,False) -> False; _ -> True")  #492 (line in Coconut source)



def test_bindings():  #496 (line in Coconut source)
    def _coconut_lambda_28(x: bool, y: bool):  #497 (line in Coconut source)
        return x and y  #497 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_28, None, lambda: {"bool": lambda: bool})  #497 (line in Coconut source)



    conjunction = _coconut_lambda_28  #497 (line in Coconut source)
    assert [*bindings(conjunction),] == [  #498 (line in Coconut source)
        (["False", "False"], Just("False")),  #499 (line in Coconut source)
        (["False", "True"], Just("False")),  #500 (line in Coconut source)
        (["True", "False"], Just("False")),  #501 (line in Coconut source)
        (["True", "True"], Just("True"))]  #502 (line in Coconut source)
    assert explainedBindings(4, conjunction) == [  #504 (line in Coconut source)
        (["False", "_"], Just("False")),  #505 (line in Coconut source)
        (["_", "False"], Just("False")),  #506 (line in Coconut source)
        (["_", "_"], Just("True"))]  #507 (line in Coconut source)



def test_comparing_functions():  #511 (line in Coconut source)
    def _coconut_lambda_29(x: int):  #512 (line in Coconut source)
        return 2 // x  #512 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_29, None, lambda: {"int": lambda: int})  #512 (line in Coconut source)



    half = _coconut_lambda_29  #512 (line in Coconut source)
    def _coconut_lambda_30(x: bool):  #513 (line in Coconut source)
        return not x  #513 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_30, None, lambda: {"bool": lambda: bool})  #513 (line in Coconut source)



    assert [*funToList(_coconut_lambda_30),] == [True, False]  #513 (line in Coconut source)
    assert [*_coconut_iter_getitem(funToListMaybe(half), _coconut.slice(None, 3)),] == [nothing, Just(2), Just(-2)]  #514 (line in Coconut source)
    assert areEqualFor(9, half, half)  #515 (line in Coconut source)
    def _coconut_lambda_31(x: int):  #516 (line in Coconut source)
        return x  #516 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_31, None, lambda: {"int": lambda: int})  #516 (line in Coconut source)



    assert not areEqualFor(9, half, _coconut_lambda_31)  #516 (line in Coconut source)
    def _coconut_lambda_32(x: int):  #517 (line in Coconut source)
        return x  #517 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_32, None, lambda: {"int": lambda: int})  #517 (line in Coconut source)



    def _coconut_lambda_33(x: int):  #517 (line in Coconut source)
        return 2 * x  #517 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_33, None, lambda: {"int": lambda: int})  #517 (line in Coconut source)



    assert areEqualFor(1, (_coconut_lambda_32), (_coconut_lambda_33))  #517 (line in Coconut source)
    def _coconut_lambda_34(x: int):  #518 (line in Coconut source)
        return 0  #518 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_34, None, lambda: {"int": lambda: int})  #518 (line in Coconut source)



    def _coconut_lambda_35(x: int):  #518 (line in Coconut source)
        return x  #518 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_35, None, lambda: {"int": lambda: int})  #518 (line in Coconut source)



    assert compareFor(9, (_coconut_lambda_34), (_coconut_lambda_35)) == LT()  #518 (line in Coconut source)


# Errors:



def test_errors():  #524 (line in Coconut source)
    def _coconut_lambda_36(x: int):  #525 (line in Coconut source)
        return 1 // x < 2  #525 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_36, None, lambda: {"int": lambda: int})  #525 (line in Coconut source)



    broken = _coconut_lambda_36  #525 (line in Coconut source)
    assert (isinstance)(raised(lambda: holds(9, broken)), ZeroDivisionError)  #526 (line in Coconut source)
    assert not Error.holds(9, broken) and Error.fails(9, broken)  #527 (line in Coconut source)
    assert (  #528 (line in Coconut source)
        Error.counterExample(9, broken) == Just(["0",])  #529 (line in Coconut source)
        and Error.counterExamples(3, broken) == [["0",],])  #530 (line in Coconut source)
    assert Error.exists(9, broken) and Error.witness(9, broken) == Just(["1",])  #532 (line in Coconut source)
    assert Error.witnesses(3, broken) == [["1",], ["(-1)",]]  #533 (line in Coconut source)
    assert Error.errorToNothing(lambda: [][0]) == nothing  #534 (line in Coconut source)
    assert Error.errorToNothing(lambda: 1) == Just(1)  #535 (line in Coconut source)
    assert (isinstance)(Error.errorToLeft(lambda: 1 // 0), Left)  #536 (line in Coconut source)
    assert Error.errorToFalse(lambda: error("no")) is False  #537 (line in Coconut source)
    assert Error.errorToTrue(lambda: error("no")) is True  #538 (line in Coconut source)
    assert Error.fromError(5, lambda: 1 // 0) == 5  #539 (line in Coconut source)
    nope = lambda: error("no")  #540 (line in Coconut source)
    never = lambda: error("never")  #541 (line in Coconut source)
    assert ((_coconut_op_U3f_U3d_U3d_U3f)(nope, never)) and not ((_coconut_op_U21_U3d_U3d_U21)(nope, never)) and ((_coconut_op_U21_U3d_U3d_U21)(nope, nope))  #542 (line in Coconut source)
    assert ((_coconut_op_U21_U3d_U3d_U21)((lambda: 1), (lambda: 1))) and not ((_coconut_op_U3f_U3d_U3d_U3f)((lambda: 1), nope))  #543 (line in Coconut source)


# Statistics:



def test_statistics(capsys: T.Any):  #549 (line in Coconut source)
    @_coconut_tco  #550 (line in Coconut source)
    def _coconut_lambda_37(xs: T.List[int]):  #550 (line in Coconut source)
        return _coconut_tail_call_of(len)(xs)  #550 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_37, None, lambda: {"T": lambda: T, "int": lambda: int})  #550 (line in Coconut source)



    length = _coconut_lambda_37  #550 (line in Coconut source)
    assert output(classStats(100, length), capsys) == (  #551 (line in Coconut source)
        "0:  1/100  1%\n1:  6/100  6%\n2: 16/100 16%\n3: 25/100 25%\n"  #552 (line in Coconut source)
        + "4: 26/100 26%\n5: 18/100 18%\n6:  7/100  7%\n7:  1/100  1%\n")  #553 (line in Coconut source)
    assert output(classStatsT(3, length), capsys) == (  #555 (line in Coconut source)
        "      tot   0  1  2\n\ntot:    4   1  1  2\n  0:    1   1  0  0\n"  #556 (line in Coconut source)
        + "  1:    2   0  1  1\n  2:    1   0  0  1\n")  #557 (line in Coconut source)
    def _coconut_lambda_38(xs: T.List[int]):  #559 (line in Coconut source)
        return sorted(xs) == xs  #559 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_38, None, lambda: {"T": lambda: T, "int": lambda: int})  #559 (line in Coconut source)



    ordered = [("ordered", _coconut_lambda_38),]  #559 (line in Coconut source)
    assert output(conditionStats(1000, ordered), capsys) == "ordered: 131/1000 13%\n"  #560 (line in Coconut source)
    assert output(conditionStatsT(10, ordered), capsys) == (  #561 (line in Coconut source)
        "  total: 1 1 2 4 8 16 32 64 128 256\nordered: 1 1 2 3 5  7 11 15  22  30\n")  #562 (line in Coconut source)
    assert (  #564 (line in Coconut source)
        output(conditionStats(10, [("odd", lambda x: x % 2 == 1),], int), capsys)  #565 (line in Coconut source)
        == "odd: 5/10 50%\n")  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statistics)  #549 (line in Coconut source)


def test_classify():  #570 (line in Coconut source)
    assert classify([1, 2, 3, 1, 2, 1]) == [[1, 1, 1], [2, 2], [3,]]  #571 (line in Coconut source)
    assert classifyOn((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ())), range(7)) == [[0, 3, 6], [1, 4], [2, 5]]  #572 (line in Coconut source)
    assert countsOn(len, ["a", "bc", "d"]) == [(1, 2), (2, 1)]  #573 (line in Coconut source)


# Utils:



@pytest.mark.parametrize(  #579 (line in Coconut source)
    "tp", [Int1, Int2, Int3, Int4, Word1, Word2, Word3, Word4, Nat1, Nat5, Nat7, A])  #580 (line in Coconut source)
@_coconut_lazy_annotated  #582 (line in Coconut source)
def test_modular_numbers_are_rings(tp: T.Any):  #582 (line in Coconut source)
    assertHolds(600, typed(okNum, tp))  #583 (line in Coconut source)
    assertHolds(600, typed(okEqOrd, tp))  #584 (line in Coconut source)



def test_operators():  #587 (line in Coconut source)
    assert holds(200, isDistributiveOver((_coconut.operator.mul), (_coconut.operator.add)))  #588 (line in Coconut source)
    assert fails(200, isDistributiveOver((_coconut.operator.add), (_coconut.operator.mul)))  #589 (line in Coconut source)
    assert holds(200, isRightDistributiveOver((_coconut.operator.mul), (_coconut.operator.add)))  #590 (line in Coconut source)
    assert holds(200, isFlipped((_coconut.operator.lt), (_coconut.operator.gt)))  #591 (line in Coconut source)
    assert holds(200, isTotalOrder((_coconut.operator.le))) and fails(200, isTotalOrder((_coconut.operator.lt)))  #592 (line in Coconut source)
    assert holds(200, isStrictTotalOrder((_coconut.operator.lt))) and fails(200, isStrictTotalOrder((_coconut.operator.le)))  #593 (line in Coconut source)
    assert holds(200, isPartialOrder((_coconut.operator.le))) and holds(200, isStrictPartialOrder((_coconut.operator.lt)))  #594 (line in Coconut source)
    assert holds(200, isEquivalence(lambda x, y: x % 3 == y % 3)) and fails(  #595 (line in Coconut source)
        200, isEquivalence((_coconut.operator.le)))  #596 (line in Coconut source)
    assert holds(200, isSymmetric((_coconut.operator.eq))) and holds(200, isAsymmetric((_coconut.operator.lt)))  #598 (line in Coconut source)
    compare = lambda x, y: LT() if x < y else EQ() if x == y else GT()  #599 (line in Coconut source)
    assert holds(200, isComparison(compare)) and fails(200, isComparison(lambda x, y: LT()))  #600 (line in Coconut source)
    assert holds(200, isIdempotent(abs)) and fails(200, isIdentity(abs))  #601 (line in Coconut source)
    assert holds(200, isNeverIdentity((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #602 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[bool, int])  #603 (line in Coconut source)
    assert holds(200, typed(okEqOrd, _coconut.Annotated['(_coconut.tuple[bool, int])', _coconut_type_expr_11]))  #603 (line in Coconut source)
    assert holds(200, typed(okNumNonNegative, Nat))  #604 (line in Coconut source)
    assert holds(200, (_coconut_op_U26_U26_U26)(((_coconut_op_U3d_U3d_U3d)(abs, abs)), ((_coconut_op_U3d_U3d_U3d)((_coconut_complex_partial(_coconut.operator.add, {1: 0}, 2, ())), ident))))  #605 (line in Coconut source)
    assert holds(200, (_coconut_op_U7c_U7c_U7c)((lambda x: x < 1), (lambda x: x > 0)))  #606 (line in Coconut source)
    assert holds(200, (_coconut_op_U3d_U3d_U3d_U3d)((_coconut.operator.add), (lambda x, y: y + x)))  #607 (line in Coconut source)



def test_types():  #610 (line in Coconut source)
    assert first(4, Nat) == [0, 1, 2, 3] and Nat(2) - Nat(3) == 0  #611 (line in Coconut source)
    assert first(9, Nat3) == [0, 1, 2] and Nat3(2) + Nat3(2) == 1  #612 (line in Coconut source)
    assert first(5, NoDup[Nat]) == [[], [0,], [1,], [0, 1], [1, 0]]  #613 (line in Coconut source)
    assert first(6, Bag[Nat]) == [[], [0,], [0, 0], [1,], [0, 0, 0], [0, 1]]  #614 (line in Coconut source)
    assert first(6, Set[Nat]) == [[], [0,], [1,], [0, 1], [2,], [0, 2]]  #615 (line in Coconut source)
    assert first(6, Map[Nat, Nat]) == [[],  #616 (line in Coconut source)
        [(0, 0),],  #618 (line in Coconut source)
        [(0, 1),],  #619 (line in Coconut source)
        [(1, 0),],  #620 (line in Coconut source)
        [(0, 2),],  #621 (line in Coconut source)
        [(1, 1),]]  #622 (line in Coconut source)
    assert first(99, Space) == [*" \t\n\r\f\v",]  #624 (line in Coconut source)
    assert first(6, AlphaNum) == [*"0a1A2b",] and first(4, Alpha) == [*"aAbB",]  #625 (line in Coconut source)
    assert first(4, Digits) == ["", "0", "00", "1"]  #626 (line in Coconut source)
    assert [(len)(first(99, tp)) for tp in (Lower, Upper, Letter, Digit, AlphaNum)] == [  #627 (line in Coconut source)
        26,  #628 (line in Coconut source)
        26,  #629 (line in Coconut source)
        52,  #630 (line in Coconut source)
        10,  #631 (line in Coconut source)
        62]  #632 (line in Coconut source)



def test_extreme_numbers():  #636 (line in Coconut source)
    top, bottom = 2**63 - 1, -(2**63)  #637 (line in Coconut source)
    assert first(9, X[Int]) == [0, 1, -1, top, bottom, 2, -2, top - 1, bottom + 1]  #638 (line in Coconut source)
    assert sorted(list_(X[Int4])) == [*range(-8, 8),]  #639 (line in Coconut source)
    assert sorted(list_(X[Word4])) == [*range(16),] and first(4, X[Word4]) == [  #640 (line in Coconut source)
        0,  #641 (line in Coconut source)
        1,  #642 (line in Coconut source)
        2,  #643 (line in Coconut source)
        15]  #644 (line in Coconut source)
    assert first(9, X[Int2]) == first(9, Int2)  #646 (line in Coconut source)
    def _coconut_lambda_39(x: Int):  #647 (line in Coconut source)
        return x + 1 > x  #647 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_39, None, lambda: {"Int": lambda: Int})  #647 (line in Coconut source)



    grows = _coconut_lambda_39  #647 (line in Coconut source)
    assert holds(200, grows) and counterExample(200, typed(grows, X[Int])) == Just(  #648 (line in Coconut source)
        [str(top),])  #649 (line in Coconut source)
    assert first(4, Xs[Int]) == [[], [0,], [0, 0], [1,]]  #651 (line in Coconut source)
