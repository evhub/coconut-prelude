#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfcdd7691

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_probability.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Numeric.Probability, by way of the package's own examples."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

import prelude.Numeric.Probability.Distribution as Dist  #7 (line in Coconut source)
import prelude.Numeric.Probability.Expectation as Expectation  #8 (line in Coconut source)
import prelude.Numeric.Probability.Monad as MonadExt  #9 (line in Coconut source)
import prelude.Numeric.Probability.Object as Obj  #10 (line in Coconut source)
import prelude.Numeric.Probability.Random as Rnd  #11 (line in Coconut source)
import prelude.Numeric.Probability.Transition as Trans  #12 (line in Coconut source)
from prelude import do  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import Maybe  #13 (line in Coconut source)
from prelude import Nothing  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import over  #13 (line in Coconut source)
from prelude import pure  #13 (line in Coconut source)
from prelude import show  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #14 (line in Coconut source)
from prelude.base.deriving import Ord  #14 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.types import ErrorCall  #16 (line in Coconut source)
from prelude.Control.Monad import replicateM  #17 (line in Coconut source)
from prelude.Control.Monad import when  #17 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #19 (line in Coconut source)
from prelude.Numeric.Probability import Shape  #20 (line in Coconut source)
from prelude.Numeric.Probability import Trace  #20 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import Case  #21 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import Other  #21 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import probability  #21 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import _coconut_op_U3e_U3e_U3d_U3f  #21 (line in Coconut source)
from prelude.Numeric.Probability.Distribution import _coconut_op_U3f_U3d_U3c_U3c  #21 (line in Coconut source)
from prelude.Numeric.Probability.Percentage import display  #24 (line in Coconut source)
from prelude.Numeric.Probability.Percentage import displayBars  #24 (line in Coconut source)
from prelude.Numeric.Probability.Percentage import percent  #24 (line in Coconut source)
from prelude.Numeric.Probability.Percentage import roundRel  #24 (line in Coconut source)
from prelude.Numeric.Probability.Percentage import showPfix  #24 (line in Coconut source)
from prelude.Numeric.Probability.Simulation import _coconut_op_U7e_U2e  #27 (line in Coconut source)
from prelude.Numeric.Probability.Simulation import _coconut_op_U7e_U2e_U2e  #27 (line in Coconut source)
from prelude.Numeric.Probability.Simulation import _coconut_op_U7e_U2a_U2e  #27 (line in Coconut source)
from prelude.System.Random import mkStdGen  #32 (line in Coconut source)
from prelude.tests.helpers import raised  #33 (line in Coconut source)

die = Dist.uniform(range(1, 7))  #35 (line in Coconut source)


def test_dice() -> None:  #38 (line in Coconut source)
    assert probability((lambda x: x > 3), die) == over(1, 2)  #39 (line in Coconut source)
    assert probability((_coconut_complex_partial(_coconut.operator.eq, {1: [6, 6]}, 2, ())), replicateM(2, die)) == over(1, 36)  #40 (line in Coconut source)
    assert Dist.norm(replicateM(2, die)) == replicateM(2, die)  #41 (line in Coconut source)
    assert Dist.size(Dist.norm(die + die)) == 11  #42 (line in Coconut source)
    assert Dist.expected(die + die) == 7  #43 (line in Coconut source)
    assert Dist.expected(die * 2 - 1) == 6  #44 (line in Coconut source)
    assert Dist.expected(10 - die) == over(13, 2)  #45 (line in Coconut source)
    assert Dist.variance(die) == over(35, 12)  #46 (line in Coconut source)
    assert Dist.stdDev(die) == pytest.approx(1.7078, abs=1e-4)  #47 (line in Coconut source)
    assert abs(die - 4).decons == [  #48 (line in Coconut source)
        (0, over(1, 6)),  #49 (line in Coconut source)
        (1, over(1, 3)),  #50 (line in Coconut source)
        (2, over(1, 3)),  #51 (line in Coconut source)
        (3, over(1, 6))]  #52 (line in Coconut source)
    assert (-die).decons[0] == (-1, over(1, 6))  #54 (line in Coconut source)
    assert Dist.extract(6 / Dist.uniform([2, 4])) == [over(3, 2), 3]  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dice)  #38 (line in Coconut source)


def test_show() -> None:  #58 (line in Coconut source)
    assert show(Dist.uniform([2, 1, 1])) == "fromFreqs [(1,2 % 3),(2,1 % 3)]"  #59 (line in Coconut source)
    assert show(Just(Dist.certainly("x"))) == 'Just (fromFreqs [("x",1)])'  #60 (line in Coconut source)
    assert Dist.pretty(show, Dist.uniform([5, 10, 10])) == "10 2 % 3\n 5 1 % 3\n"  #61 (line in Coconut source)
    assert Dist.pretty(show, Dist.Dist([])) == "Impossible"  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show)  #58 (line in Coconut source)


def test_making() -> None:  #65 (line in Coconut source)
    assert Dist.choose(0.25, "a", "b").decons == [("a", 0.25), ("b", 0.75)]  #66 (line in Coconut source)
    assert Dist.enum([3, 1], "ab").decons == [("a", over(3, 4)), ("b", over(1, 4))]  #67 (line in Coconut source)
    assert Dist.linear([1, 2, 3]).decons == [(1, 0), (2, over(1, 3)), (3, over(2, 3))]  #68 (line in Coconut source)
    assert Dist.uniform(["only",]).decons == [("only", 1),]  #69 (line in Coconut source)
    assert Dist.linear(["only",]).decons == [("only", 1),]  #70 (line in Coconut source)
    normal = [p for _, p in Dist.normal(range(5)).decons]  #71 (line in Coconut source)
    assert normal == pytest.approx(normal[::-1])  #72 (line in Coconut source)
    assert max(normal) == normal[2]  #73 (line in Coconut source)
    falling = [p for _, p in Dist.negExp(range(3)).decons]  #74 (line in Coconut source)
    assert falling == sorted(falling, reverse=True)  #75 (line in Coconut source)
    assert Shape.normal(0.5) == pytest.approx(0.39894, abs=1e-5)  #76 (line in Coconut source)
    assert (isinstance)(raised(lambda: Dist.uniform([])), ErrorCall)  #77 (line in Coconut source)
    assert (isinstance)(raised(lambda: Dist.cons([(1, 0.5),])), ErrorCall)  #78 (line in Coconut source)
    assert (Dist.approx)(Dist.cons([(1, 0.5), (2, 0.5)]), Dist.uniform([2, 1]))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making)  #65 (line in Coconut source)


def test_equality() -> None:  #82 (line in Coconut source)
    assert Dist.uniform([1, 2, 1, 2]) == Dist.uniform([2, 1])  #83 (line in Coconut source)
    assert Dist.uniform([1, 2, 2]) != Dist.uniform([2, 1])  #84 (line in Coconut source)
    # what has no order stays in the order it came in
    assert Dist.extract(Dist.norm(Dist.uniform(["a", 1, "a"]))) == ["a", 1]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_equality)  #82 (line in Coconut source)


def test_selecting() -> None:  #89 (line in Coconut source)
    odds = Dist.enum([5, 3, 1, 1], "abcd")  #90 (line in Coconut source)
    assert Dist.above(over(3, 10), odds).decons == [  #91 (line in Coconut source)
        (Other(), over(1, 5)), (Case("a"), over(1, 2)), (Case("b"), over(3, 10))]  #92 (line in Coconut source)
    assert Dist.extract(Dist.below(over(1, 10), odds)) == [Other(), Case("c"), Case("d")]  #94 (line in Coconut source)
    assert [Dist.selectP(odds, p) for p in (0, 0.5, 0.6, 0.95, 2)] == [  #95 (line in Coconut source)
        "a",  #96 (line in Coconut source)
        "a",  #97 (line in Coconut source)
        "b",  #98 (line in Coconut source)
        "d",  #99 (line in Coconut source)
        "d"]  #100 (line in Coconut source)
    assert Dist.mapMaybe((lambda x: Just(x.upper()) if x < "c" else nothing), odds) == (  #102 (line in Coconut source)
        Dist.enum([5, 3], "AB"))  #103 (line in Coconut source)
    assert probability(Dist.oneOf("ab"), odds) == over(4, 5)  #105 (line in Coconut source)
    assert Dist.truth(Dist.map((_coconut_complex_partial(_coconut.operator.gt, {1: "a"}, 2, ())), odds)) == over(1, 2)  #106 (line in Coconut source)
    assert Dist.cond(Dist.choose(over(1, 3), True, False), die, Dist.certainly(1)) == (  #107 (line in Coconut source)
        Dist.enum([13, 1, 1, 1, 1, 1], range(1, 7)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selecting)  #89 (line in Coconut source)


@deriving(Ord)  #112 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Child'))  #113 (line in Coconut source)
class _coconut_union_Child(_coconut.union_base):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Boy], _coconut.typing.Type[Girl]], ...]]'  #113 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Child]]'  #113 (line in Coconut source)
    else:  #113 (line in Coconut source)
        _coconut_union_variants = ('Boy', 'Girl')  #113 (line in Coconut source)
class Boy(_coconut_union_Child, _coconut.collections.namedtuple("Boy", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class Girl(_coconut_union_Child, _coconut.collections.namedtuple("Girl", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)



if TYPE_CHECKING:  #113 (line in Coconut source)
    Child: _coconut.typing.TypeAlias = Boy | Girl  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    _coconut_union_Child.__union_variants__ = (Boy, Girl)  #113 (line in Coconut source)
    _coconut_union_Child.__union__ = _coconut_union_Child  #113 (line in Coconut source)
    Child = _coconut_union_Child  #113 (line in Coconut source)

def test_boys() -> None:  #118 (line in Coconut source)
    birth = Dist.uniform([Boy(), Girl()])  #119 (line in Coconut source)
    family = replicateM(2, birth)  #120 (line in Coconut source)
    with_boy = (_coconut_op_U3f_U3d_U3c_U3c)((lambda xs: Boy() in xs), family)  #121 (line in Coconut source)
    assert probability((_coconut_complex_partial(_coconut.operator.eq, {1: [Boy(), Boy()]}, 2, ())), with_boy) == over(1, 3)  #122 (line in Coconut source)
    assert Dist.map(((lambda _coconut_obj: _coconut_obj.count(Boy())) if TYPE_CHECKING else _coconut.operator.methodcaller("count", Boy())), (_coconut_op_U3e_U3e_U3d_U3f)(family, (lambda xs: Boy() in xs))) == Dist.enum(  #123 (line in Coconut source)
        [2, 1], [1, 2])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_boys)  #118 (line in Coconut source)


def test_monty_hall() -> None:  #128 (line in Coconut source)
    doors = {"A", "B", "C"}  #129 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def game(strategy: _coconut.typing.Callable[[str, str], str]) -> T.Any:  #131 (line in Coconut source)
        @do  #132 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Dist": lambda: not TYPE_CHECKING and Dist, "bool": lambda: not TYPE_CHECKING and bool})  #133 (line in Coconut source)
        async def play() -> Dist.Dist[bool]:  #133 (line in Coconut source)
            prize = await Dist.uniform(doors)  #134 (line in Coconut source)
            chosen = await Dist.uniform(doors)  #135 (line in Coconut source)
            opened = await Dist.uniform(doors - {prize, chosen})  #136 (line in Coconut source)
            return pure(strategy(chosen, opened) == prize)  #137 (line in Coconut source)


        return _coconut_tail_call_of(Dist.truth)(play())  #139 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(game, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T})  #131 (line in Coconut source)


    def switch(chosen: str, opened: str) -> str:  #141 (line in Coconut source)
        return next(iter(doors - {chosen, opened}))  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch, None, lambda: {"str": lambda: str})  #141 (line in Coconut source)


    assert game(lambda chosen, _: chosen) == over(1, 3)  #144 (line in Coconut source)
    assert game(switch) == over(2, 3)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monty_hall)  #128 (line in Coconut source)


def test_bayesian_network() -> None:  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def event(p: T.Any, x: str) -> T.Any:  #149 (line in Coconut source)
        return _coconut_tail_call_of(Trans.maybe)(p, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))  #149 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(event, None, lambda: {"T": lambda: T, "str": lambda: str})  #149 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def alarm(seen: T.List[str]) -> Dist.Dist[T.Any]:  #151 (line in Coconut source)
        return _coconut_tail_call_of((event(1, "E")  #152 (line in Coconut source)
            if "A" in seen  #153 (line in Coconut source)
            else event(over(1, 2), "E")  #154 (line in Coconut source)
            if "B" in seen  #155 (line in Coconut source)
            else Trans.id))(  #156 (line in Coconut source)
            seen)  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(alarm, None, lambda: {"T": lambda: T, "str": lambda: str, "Dist": lambda: Dist})  #151 (line in Coconut source)


    network = MonadExt.compose([event(over(1, 10), "A"), event(over(1, 5), "B"), alarm])([])  #159 (line in Coconut source)
    assert probability((lambda xs: "E" in xs), network) == over(19, 100)  #162 (line in Coconut source)
    given = Dist.filter((lambda xs: "E" in xs), network)  #163 (line in Coconut source)
    assert probability((lambda xs: "A" in xs), given) == over(10, 19)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bayesian_network)  #148 (line in Coconut source)


def test_transitions() -> None:  #167 (line in Coconut source)
    step = Trans.enum([1, 2, 1], [(_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())), ident, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))])  #168 (line in Coconut source)
    assert Trans.compose([step,] * 2)(0) == Dist.enum([1, 4, 6, 4, 1], range(-2, 3))  #169 (line in Coconut source)
    assert Trans.compose([step,] * 2)(0) == Dist.norm(MonadExt.iterate(2, step)(0))  #170 (line in Coconut source)
    assert Trans.compose([])(5) == Dist.certainly(5)  #171 (line in Coconut source)
    either_ = Trans.uniformT([Trans.apply((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), step])  #172 (line in Coconut source)
    assert Dist.expected(either_(0)) == over(1, 2)  #173 (line in Coconut source)
    assert Trans.map(abs, step)(0) == Dist.uniform([0, 1])  #174 (line in Coconut source)
    assert Trans.enumT([1, 1], [Trans.id, step])(3) == Dist.enum([1, 6, 1], [2, 3, 4])  #175 (line in Coconut source)
    assert Trans.linear([ident, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))])(3) == Dist.linear([3, 4])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transitions)  #167 (line in Coconut source)


def test_until_left() -> None:  #179 (line in Coconut source)
    from prelude import Left  #180 (line in Coconut source)
    from prelude import Right  #180 (line in Coconut source)

    # three throws at most, stopping at a six
    @_coconut_tco  #183 (line in Coconut source)
    def throw(n: int) -> T.Any:  #183 (line in Coconut source)
        if n == 0:  #185 (line in Coconut source)
            return _coconut_tail_call_of(Dist.certainly)(Left("lost"))  #184 (line in Coconut source)
        return _coconut_tail_call_of(Dist.choose)(over(1, 6), Left("won"), Right(n - 1))  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw, None, lambda: {"int": lambda: int, "T": lambda: T})  #183 (line in Coconut source)


    assert Trans.untilLeft(throw, Dist.certainly(3)) == Dist.enum(  #189 (line in Coconut source)
        [125, 91], ["lost", "won"])  #190 (line in Coconut source)

    def by_itself(again: T.Any) -> T.Any:  #193 (line in Coconut source)
        return lambda n: (  #194 (line in Coconut source)
            pure("lost")  #195 (line in Coconut source)
            if n == 0  #196 (line in Coconut source)
            else (_bound)(ExceptT(Dist.choose(over(1, 6), True, False).__fmap__(Right)),  #197 (line in Coconut source)
                (lambda won: pure("won") if won else again(n - 1))))  #198 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_itself, None, lambda: {"T": lambda: T})  #193 (line in Coconut source)


    assert Trans.fix(by_itself, Dist.certainly(3)) == Dist.enum(  #202 (line in Coconut source)
        [125, 91], ["lost", "won"])  #203 (line in Coconut source)
    # with floats, what goes on forever ends
    forever = Trans.untilLeft(  #206 (line in Coconut source)
        (lambda n: Dist.choose(0.5, Left(n % 2), Right(n + 1))), Dist.certainly(0))  #207 (line in Coconut source)
    assert dict(forever.decons) == pytest.approx({0: 2 / 3, 1: 1 / 3})  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_until_left)  #179 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _bound(m: T.Any, func: T.Any) -> T.Any:  #212 (line in Coconut source)
    return _coconut_tail_call_of(m.__bind__)(func)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #212 (line in Coconut source)


def test_loops() -> None:  #215 (line in Coconut source)
    assert MonadExt.while_((_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ())), (lambda x: [x + 1,]))(0) == [5,]  #216 (line in Coconut source)
    assert MonadExt.doWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 5}, 2, ())), (lambda x: [x + 1,]))(7) == [8,]  #217 (line in Coconut source)
    assert MonadExt.walk(3, (lambda x: [x + 1,]))(0) == [[0, 1, 2],]  #218 (line in Coconut source)
    assert Trace.walk(3, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))(1) == [1, 2, 4]  #219 (line in Coconut source)
    spaces = Trace.walk(3, _coconut.operator.methodcaller("__bind__", Trans.uniform([ident, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))])))(Dist.certainly(0))  #220 (line in Coconut source)
    assert spaces[2] == Dist.enum([1, 2, 1], range(3))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_loops)  #215 (line in Coconut source)


def test_random() -> None:  #224 (line in Coconut source)
    g = mkStdGen(7)  #225 (line in Coconut source)
    throws = Rnd.runSeed(g, replicateM(600, Rnd.pick(die)))  #226 (line in Coconut source)
    assert set(throws) == set(range(1, 7))  #227 (line in Coconut source)
    assert unIO(Rnd.run(Rnd.pick(Dist.certainly("x")))) == "x"  #228 (line in Coconut source)

    @_coconut_tco  #230 (line in Coconut source)
    def grow(height: int) -> Dist.Dist[int]:  #230 (line in Coconut source)
        return _coconut_tail_call_of(Dist.uniform)([height, height + 1])  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(grow, None, lambda: {"int": lambda: int, "Dist": lambda: Dist})  #230 (line in Coconut source)


    once = Rnd.runSeed(g, ((_coconut_op_U7e_U2e)(400, grow))(0))  #232 (line in Coconut source)
    assert Dist.extract(once) == [0, 1]  #233 (line in Coconut source)
    assert float(Dist.expected(once)) == pytest.approx(0.5, abs=0.1)  #234 (line in Coconut source)
    later = Rnd.runSeed(g, ((_coconut_op_U7e_U2a_U2e)((400, 4), grow))(0))  #235 (line in Coconut source)
    assert float(Dist.expected(later)) == pytest.approx(2, abs=0.3)  #236 (line in Coconut source)
    history = Rnd.runSeed(g, ((_coconut_op_U7e_U2e_U2e)((400, 3), grow))(0))  #237 (line in Coconut source)
    assert [float(Dist.expected(x)) for x in history] == pytest.approx(  #238 (line in Coconut source)
        [0, 0.5, 1], abs=0.2)  #239 (line in Coconut source)
    # and with what's random already
    same = Rnd.runSeed(g, ((_coconut_op_U7e_U2e)(400, Rnd.change(grow)))(0))  #242 (line in Coconut source)
    assert same == once, TYPE_CHECKING or _coconut_assert_msg('same == once', 'same', same, 'once', once)  #243 (line in Coconut source)
    common = Rnd.runSeed(g, Rnd.above(0.9, ((_coconut_op_U7e_U2e)(10, Dist.certainly))("x")))  #244 (line in Coconut source)
    assert common.decons == [(Other(), 0), (Case("x"), 1)]  #245 (line in Coconut source)
    rare = Rnd.runSeed(g, Rnd.below(0.9, ((_coconut_op_U7e_U2e)(10, Dist.certainly))("x")))  #246 (line in Coconut source)
    assert rare.decons == [(Other(), 1),]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random)  #224 (line in Coconut source)


def test_objects() -> None:  #250 (line in Coconut source)
    @do  #251 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #252 (line in Coconut source)
    async def walk(x: int) -> T.Any:  #252 (line in Coconut source)
        step = await Obj.enum([1, 3], [-1, 1])  #253 (line in Coconut source)
        other = await Obj.uniform([0, 10])  #254 (line in Coconut source)
        return pure(x + step + other)  #255 (line in Coconut source)


    exact = Dist.norm(Dist.certainly(5).__bind__(walk))  #257 (line in Coconut source)
    assert exact == Dist.enum([1, 3, 1, 3], [4, 6, 14, 16])  #258 (line in Coconut source)
    assert Rnd.runSeed(mkStdGen(1), walk(5)) in Dist.extract(exact)  #259 (line in Coconut source)
    assert unIO(Rnd.run(Obj.normal([3,]))) == 3  #260 (line in Coconut source)

    @do  #262 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ExceptT": lambda: not TYPE_CHECKING and ExceptT, "str": lambda: not TYPE_CHECKING and str, "Dist": lambda: not TYPE_CHECKING and Dist, "int": lambda: not TYPE_CHECKING and int})  #263 (line in Coconut source)
    async def careful() -> ExceptT[str, Dist.Dist, int]:  #263 (line in Coconut source)
        x = await Obj.uniform([1, 2, 3])  #264 (line in Coconut source)
        await when(x > 2, throwError("too much"))  #265 (line in Coconut source)
        return pure(x)  #266 (line in Coconut source)


    assert Dist.size(Dist.certainly(()).__bind__(lambda _: runExceptT(careful()))) == 3  #268 (line in Coconut source)
    assert Dist.linear([1, 2]) == Dist.certainly(()).__bind__(lambda _: Obj.linear([1, 2]))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_objects)  #250 (line in Coconut source)


def test_expectation() -> None:  #272 (line in Coconut source)
    assert Expectation.expected([1, 2, [3, 5]]) == over(7, 3)  #273 (line in Coconut source)
    assert Expectation.expected(Dist.uniform([die, Dist.certainly(1)])) == over(9, 4)  #274 (line in Coconut source)
    assert Expectation.variance(Dist.uniform([[1, 3], [4,]])) == 1  #275 (line in Coconut source)
    assert Expectation.stdDev(Dist.uniform([1, 3])) == 1  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expectation)  #272 (line in Coconut source)


def test_percentages(capsys: T.Any) -> None:  #279 (line in Coconut source)
    assert [showPfix(n, x) for n, x in [(1, 0.5), (0, 1), (2, 0.0001), (1, over(1, 3))]] == [  #280 (line in Coconut source)
        " 50.0%", "100%", "  0.01%", " 33.3%"]  #281 (line in Coconut source)
    assert percent(5) == over(1, 20)  #283 (line in Coconut source)
    assert roundRel(2, 0.12345) == 0.12  #284 (line in Coconut source)
    unIO(display(1, Dist.uniform([1, 1, 2])))  #285 (line in Coconut source)
    unIO(displayBars(0, 10, Dist.uniform([1, 1, 1, 2])))  #286 (line in Coconut source)
    unIO(Dist.display(Dist.certainly(1)))  #287 (line in Coconut source)
    assert capsys.readouterr().out == (  #288 (line in Coconut source)
        "1  66.7%\n2  33.3%\n" + "1  75% ********\n2  25% **\n" + "1 1\n")  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_percentages)  #279 (line in Coconut source)


def test_dice_until_three() -> None:  #293 (line in Coconut source)
    """The best way to play for the sum of throws that ends at a 3, where everything's lost."""  #294 (line in Coconut source)

    if TYPE_CHECKING:  #296 (line in Coconut source)
        @_coconut_tco  #296 (line in Coconut source)
        def play(score: Maybe[int]) -> Dist.Dist[Maybe[int]]:  #296 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #296 (line in Coconut source)
                if _coconut.isinstance(score, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(score, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #296 (line in Coconut source)
                    pass  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    _coconut.match_must_be_total(score)  #296 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #299 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
            if _coconut.isinstance(score, Just):  #298 (line in Coconut source)
                _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(score))[0]  #298 (line in Coconut source)
                if _coconut_case_n_0 < 18:  #298 (line in Coconut source)
                    return die.__fmap__(lambda x: Just(_coconut_case_n_0 + x) if x != 3 else nothing)  #298 (line in Coconut source)
            if _coconut.isinstance(score, Just):  #299 (line in Coconut source)
                _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(score))[0]  #299 (line in Coconut source)
                return Dist.certainly(Just(_coconut_case_n_1))  #299 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #300 (line in Coconut source)
            if _coconut.is_instance(score, _coconut_case_instance_0):  #300 (line in Coconut source)
                return Dist.certainly(nothing)  #300 (line in Coconut source)

            raise _coconut.NotImplementedError  #296 (line in Coconut source)
    else:  #296 (line in Coconut source)
        @_coconut_tco  #296 (line in Coconut source)
        @_coconut_match_params('1 score', {"score": 'Maybe[int]', "return": 'Dist.Dist[Maybe[int]]'}, closure={"Maybe": lambda: Maybe, "int": lambda: int, "Dist": lambda: Dist})  #296 (line in Coconut source)
        def play(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #296 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
            if not TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #296 (line in Coconut source)
            if not _coconut_match_check_0:  #298 (line in Coconut source)
                if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #298 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #298 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #298 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_0[0]  #298 (line in Coconut source)
                            if not _coconut_match_kwargs:  #298 (line in Coconut source)
                                _coconut_match_check_0 = True  #298 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #298 (line in Coconut source)
                            _coconut_match_check_0 = None  #298 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #298 (line in Coconut source)
                if _coconut_match_check_0:  #298 (line in Coconut source)
                    n = _coconut_match_set_name_n  #298 (line in Coconut source)
                    if n < 18:  #298 (line in Coconut source)

                        return _coconut_tail_call_of(die.__fmap__)(lambda x: Just(n + x) if x != 3 else nothing)  #298 (line in Coconut source)
                    else:  #298 (line in Coconut source)
                        _coconut_match_check_0 = False  #298 (line in Coconut source)

            if not _coconut_match_check_0:  #299 (line in Coconut source)
                if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #299 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_2 or _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #299 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_2 else _coconut_match_temp_2  # type: _coconut_matched_fields  #299 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #299 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_3[0]  #299 (line in Coconut source)
                            if not _coconut_match_kwargs:  #299 (line in Coconut source)
                                _coconut_match_check_0 = True  #299 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #299 (line in Coconut source)
                            _coconut_match_check_0 = None  #299 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #299 (line in Coconut source)
                if _coconut_match_check_0:  #299 (line in Coconut source)
                    n = _coconut_match_set_name_n  #299 (line in Coconut source)

                    return _coconut_tail_call_of(Dist.certainly)(Just(n))  #299 (line in Coconut source)

            if not _coconut_match_check_0:  #300 (line in Coconut source)
                if _coconut_match_args_len == 1:  #300 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #300 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #300 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #300 (line in Coconut source)
                            if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                _coconut_match_check_0 = True  #300 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #300 (line in Coconut source)
                            _coconut_match_check_0 = None  #300 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #300 (line in Coconut source)
                if _coconut_match_check_0:  #300 (line in Coconut source)

                    return _coconut_tail_call_of(Dist.certainly)(nothing)  #300 (line in Coconut source)


            if not _coconut_match_check_0:  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def play', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #296 (line in Coconut source)




    game = Trans.compose([play,] * 18)(Just(0))  #302 (line in Coconut source)
    assert Dist.sumP(game.decons) == 1  #303 (line in Coconut source)
    @memoize(None)  #305 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #306 (line in Coconut source)
    def _coconut_where_lost_0(n: int) -> T.Any:  #306 (line in Coconut source)
        return (1 + sum((_coconut_where_lost_0(n + x) for x in (1, 2, 4, 5, 6)))) * over(1, 6) if n < 18 else 0  #307 (line in Coconut source)


    assert probability(Dist.just(nothing), game) == _coconut_where_lost_0(0)  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dice_until_three)  #293 (line in Coconut source)
