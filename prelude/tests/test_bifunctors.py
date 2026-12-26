#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x755ce712

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_bifunctors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Bifunctor's types, Data.Biapplicative, and Data.Functor.Contravariant's Divisible and Compose."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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


from prelude import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude.base.classes import asTypeOf  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.foldable import foldMap  #8 (line in Coconut source)
from prelude.base.foldable import toList  #8 (line in Coconut source)
from prelude.base.foldable import traverse  #8 (line in Coconut source)
from prelude.base.types import EQ  #9 (line in Coconut source)
from prelude.base.types import GT  #9 (line in Coconut source)
from prelude.base.types import LT  #9 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #10 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #11 (line in Coconut source)
from prelude.Control.Category import andThen  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #14 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #15 (line in Coconut source)
from prelude.Control.Monad.Writer import writer  #15 (line in Coconut source)
from prelude.Data.Biapplicative import biap  #16 (line in Coconut source)
from prelude.Data.Biapplicative import biliftA2  #16 (line in Coconut source)
from prelude.Data.Biapplicative import biliftA3  #16 (line in Coconut source)
from prelude.Data.Biapplicative import bipure  #16 (line in Coconut source)
from prelude.Data.Biapplicative import traverseBia  #16 (line in Coconut source)
from prelude.Data.Biapplicative import _coconut_op_U3c_U3c_U24_U3e_U3e  #16 (line in Coconut source)
from prelude.Data.Biapplicative import _coconut_op_U3c_U3c_U2a_U3e_U3e  #16 (line in Coconut source)
from prelude.Data.Biapplicative import _coconut_op_U2a_U3e_U3e  #16 (line in Coconut source)
from prelude.Data.Biapplicative import _coconut_op_U3c_U3c_U2a  #16 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldMap  #27 (line in Coconut source)
from prelude.Data.Bifoldable import bisum  #27 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #28 (line in Coconut source)
from prelude.Data.Bifunctor import first  #28 (line in Coconut source)
from prelude.Data.Bifunctor import second  #28 (line in Coconut source)
from prelude.Data.Bifunctor.Biap import Biap  #29 (line in Coconut source)
from prelude.Data.Bifunctor.Biff import Biff  #30 (line in Coconut source)
from prelude.Data.Bifunctor.Clown import Clown  #31 (line in Coconut source)
from prelude.Data.Bifunctor.Fix import In  #32 (line in Coconut source)
from prelude.Data.Bifunctor.Flip import Flip  #33 (line in Coconut source)
from prelude.Data.Bifunctor.Functor import biduplicate  #34 (line in Coconut source)
from prelude.Data.Bifunctor.Functor import biextract  #34 (line in Coconut source)
from prelude.Data.Bifunctor.Functor import bifmap  #34 (line in Coconut source)
from prelude.Data.Bifunctor.Functor import bijoin  #34 (line in Coconut source)
from prelude.Data.Bifunctor.Functor import biliftM  #34 (line in Coconut source)
from prelude.Data.Bifunctor.Functor import bireturn  #34 (line in Coconut source)
from prelude.Data.Bifunctor.Join import Join  #42 (line in Coconut source)
from prelude.Data.Bifunctor.Joker import Joker  #43 (line in Coconut source)
from prelude.Data.Bifunctor.Product import Pair  #44 (line in Coconut source)
from prelude.Data.Bifunctor.Sum import L2  #45 (line in Coconut source)
from prelude.Data.Bifunctor.Sum import R2  #45 (line in Coconut source)
from prelude.Data.Bifunctor.Tannen import Tannen  #46 (line in Coconut source)
from prelude.Data.Bifunctor.Tannen import runTannen  #46 (line in Coconut source)
from prelude.Data.Bifunctor.Wrapped import WrappedBifunctor  #47 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #48 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #49 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #50 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Equivalence  #51 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Op  #51 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Predicate  #51 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #51 (line in Coconut source)
from prelude.Data.Functor.Contravariant import defaultComparison  #51 (line in Coconut source)
from prelude.Data.Functor.Contravariant import defaultEquivalence  #51 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Compose import ComposeCF  #59 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Compose import ComposeFC  #59 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import choose  #60 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import chosen  #60 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import conquer  #60 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import divide  #60 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import divided  #60 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import liftD  #60 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import lose  #60 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import lost  #60 (line in Coconut source)
from prelude.Data.Functor.Product import Pair as FPair  #70 (line in Coconut source)
from prelude.Data.List import sortBy  #71 (line in Coconut source)
from prelude.Data.Monoid import Sum  #72 (line in Coconut source)
from .helpers import raised  #73 (line in Coconut source)

up = (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #75 (line in Coconut source)

# every one of these holds a 1 on the left and a 2 on the right, as far as it has them
BOTH = [  #78 (line in Coconut source)
    (1, 2),  #79 (line in Coconut source)
    Flip((2, 1)),  #80 (line in Coconut source)
    WrappedBifunctor((1, 2)),  #81 (line in Coconut source)
    Biff(([1,], Just(2))),  #82 (line in Coconut source)
    Tannen([(1, 2),]),  #83 (line in Coconut source)
    Pair((1, 2), Right(2)),  #84 (line in Coconut source)
    Pair(Left(1), Left(1)),  #85 (line in Coconut source)
    L2((1, 2)),  #86 (line in Coconut source)
    R2(Left(1)),  #87 (line in Coconut source)
    Clown([1,]),  #88 (line in Coconut source)
    Joker([2,]),  #89 (line in Coconut source)
    Biap((1, 2))]  #90 (line in Coconut source)


def test_bimap() -> None:  #94 (line in Coconut source)
    assert [bimap(up, str, x) for x in BOTH] == [  #95 (line in Coconut source)
        (2, "2"),  #96 (line in Coconut source)
        Flip(("2", 2)),  #97 (line in Coconut source)
        WrappedBifunctor((2, "2")),  #98 (line in Coconut source)
        Biff(([2,], Just("2"))),  #99 (line in Coconut source)
        Tannen([(2, "2"),]),  #100 (line in Coconut source)
        Pair((2, "2"), Right("2")),  #101 (line in Coconut source)
        Pair(Left(2), Left(2)),  #102 (line in Coconut source)
        L2((2, "2")),  #103 (line in Coconut source)
        R2(Left(2)),  #104 (line in Coconut source)
        Clown([2,]),  #105 (line in Coconut source)
        Joker(["2",]),  #106 (line in Coconut source)
        Biap((2, "2"))]  #107 (line in Coconut source)
    assert all((bimap(ident, ident, x) == x for x in BOTH))  #109 (line in Coconut source)
    assert all((first(up, second(str, x)) == bimap(up, str, x) for x in BOTH))  #110 (line in Coconut source)
    # (a tuple is also a list, all of which fmap maps)
    assert all((fmap(str, x) == second(str, x) for x in BOTH[1:]))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bimap)  #94 (line in Coconut source)


def test_folds() -> None:  #115 (line in Coconut source)
    sides = [bifoldMap(lambda x: [("l", x),], lambda x: [("r", x),], x) for x in BOTH]  #116 (line in Coconut source)
    assert sides == [  #117 (line in Coconut source)
        [("l", 1), ("r", 2)],  #118 (line in Coconut source)
        [("r", 2), ("l", 1)],  #119 (line in Coconut source)
        [("l", 1), ("r", 2)],  #120 (line in Coconut source)
        [("l", 1), ("r", 2)],  #121 (line in Coconut source)
        [("l", 1), ("r", 2)],  #122 (line in Coconut source)
        [("l", 1), ("r", 2), ("r", 2)],  #123 (line in Coconut source)
        [("l", 1), ("l", 1)],  #124 (line in Coconut source)
        [("l", 1), ("r", 2)],  #125 (line in Coconut source)
        [("l", 1),],  #126 (line in Coconut source)
        [("l", 1),],  #127 (line in Coconut source)
        [("r", 2),],  #128 (line in Coconut source)
        [("l", 1), ("r", 2)]]  #129 (line in Coconut source)
    assert [bisum(x) for x in BOTH] == [3, 3, 3, 3, 3, 5, 2, 3, 1, 1, 2, 3]  #131 (line in Coconut source)
    assert [list(toList(x)) for x in BOTH[1:]] == [  #132 (line in Coconut source)
        [2,], [2,], [2,], [2,], [2, 2], [], [2,], [], [], [2,], [2,]]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #115 (line in Coconut source)


def test_traversals() -> None:  #137 (line in Coconut source)
    # (from the left, then the right)
    assert [bitraverse(lambda x: Just(x + 1), lambda y: Just(str(y)), x) for x in BOTH] == [  #139 (line in Coconut source)
        Just(bimap(up, str, x)) for x in BOTH]  #140 (line in Coconut source)
    assert all(  #142 (line in Coconut source)
        (bitraverse(Just, const(nothing), x) == nothing  #143 (line in Coconut source)
        for x in BOTH[1:]  #144 (line in Coconut source)
        if list(toList(x))))  #145 (line in Coconut source)
    assert traverse(lambda x: [x, -x], Tannen([(1, 2),])) == [  #147 (line in Coconut source)
        Tannen([(1, 2),]), Tannen([(1, -2),])]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traversals)  #137 (line in Coconut source)


def test_biapplicative() -> None:  #152 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), (1, 2), (3, 4)) == (4, 8)  #153 (line in Coconut source)
    assert biap((up, str), (1, 2)) == (2, "2") == ((_coconut_op_U3c_U3c_U2a_U3e_U3e)((up, str), (1, 2)))  #154 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U24_U3e_U3e)((lambda x: (up(x), str(x))), 1)) == (2, "1")  #155 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U2a)((1, 2), (3, 4))) == (1, 2)  #156 (line in Coconut source)
    assert ((_coconut_op_U2a_U3e_U3e)((1, 2), (3, 4))) == (3, 4)  #157 (line in Coconut source)
    assert (  #158 (line in Coconut source)
        biliftA3(lambda a, b, c: a + b + c, lambda a, b, c: [a, b, c], (1, 2), (3, 4), (5, 6))  #159 (line in Coconut source)
        == (9, [2, 4, 6]))  #160 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.add), Const(1), Const(2)) == Const(3)  #162 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), Pair((1, 2), (3, 4)), Pair((5, 6), (7, 8))) == Pair(  #163 (line in Coconut source)
        (6, 12), (10, 32))  #164 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), Biff((Just(1), [2, 3])), Biff((Just(3), [4,]))) == Biff(  #166 (line in Coconut source)
        (Just(4), [8, 12]))  #167 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), Clown([1,]), Clown([2, 3])) == Clown([3, 4])  #169 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), Joker([1,]), Joker([2, 3])) == Joker([2, 3])  #170 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), Tannen(Just((1, 2))), Tannen(Just((3, 4)))) == Tannen(  #171 (line in Coconut source)
        Just((4, 8)))  #172 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), Flip((1, 2)), Flip((3, 4))) == Flip((3, 6))  #174 (line in Coconut source)
    assert biliftA2((_coconut.operator.add), (_coconut.operator.mul), bipure(1, 2), (3, 4)) == (4, 8)  #175 (line in Coconut source)
    assert traverseBia(lambda x: (x, str(x)), [1, 2, 3]) == ([1, 2, 3], ["1", "2", "3"])  #176 (line in Coconut source)
    assert (isinstance)(raised(lambda: biliftA2((_coconut.operator.add), (_coconut.operator.add), 1, 2)), TypeError)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_biapplicative)  #152 (line in Coconut source)


def test_join() -> None:  #180 (line in Coconut source)
    assert fmap(up, Join((1, 2))) == Join((2, 3))  #181 (line in Coconut source)
    assert foldMap(lambda x: [x,], Join((1, 2))) == [1, 2]  #182 (line in Coconut source)
    assert traverse(lambda x: Just(x + 1), Join((1, 2))) == Just(Join((2, 3)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_join)  #180 (line in Coconut source)


def test_fix() -> None:  #186 (line in Coconut source)
    # (a list from its end: pairs of the rest and a last element, that might be nothing)
    layered = In(Tannen(Just((In(Tannen(nothing)), 5))))  #188 (line in Coconut source)
    assert fmap(up, layered) == In(Tannen(Just((In(Tannen(nothing)), 6))))  #189 (line in Coconut source)
    assert list(toList(layered)) == [5,]  #190 (line in Coconut source)
    assert traverse(lambda x: Just(x * 2), layered) == Just(  #191 (line in Coconut source)
        In(Tannen(Just((In(Tannen(nothing)), 10)))))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fix)  #186 (line in Coconut source)


def test_functor() -> None:  #196 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #197 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #197 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #197 (line in Coconut source)
            x = _coconut_sentinel  #197 (line in Coconut source)
            y = _coconut_sentinel  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #197 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #197 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #197 (line in Coconut source)
        if _coconut_match_kwargs:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
        x = _coconut_match_set_name_x  #197 (line in Coconut source)
        y = _coconut_match_set_name_y  #197 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #197 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)
        return (y, x)  #197 (line in Coconut source)

    swap = _coconut_lambda_0  #197 (line in Coconut source)
    assert bifmap(swap, Tannen([(1, 2),])) == Tannen([(2, 1),])  #198 (line in Coconut source)
    assert bifmap(swap, L2((1, 2))) == L2((1, 2))  #199 (line in Coconut source)
    assert bifmap(swap, R2((1, 2))) == R2((2, 1))  #200 (line in Coconut source)
    assert bifmap(swap, Pair((1, 2), (3, 4))) == Pair((1, 2), (4, 3))  #201 (line in Coconut source)
    assert ((asTypeOf)(bireturn(Tannen, (1, 2)).runTannen, [])) == [(1, 2),]  #202 (line in Coconut source)
    assert bijoin(Tannen([Tannen([(1, 2),]), Tannen([(3, 4),])])) == Tannen(  #203 (line in Coconut source)
        [(1, 2), (3, 4)])  #204 (line in Coconut source)
    assert bijoin(R2(L2((1, 2)))) == L2((1, 2))  #206 (line in Coconut source)
    assert bijoin(L2((1, 2))) == L2((1, 2))  #207 (line in Coconut source)
    assert biextract(Pair((1, 2), (3, 4))) == (3, 4)  #208 (line in Coconut source)
    assert biduplicate(Pair((1, 2), (3, 4))) == Pair((1, 2), Pair((1, 2), (3, 4)))  #209 (line in Coconut source)
    assert biliftM(swap, Tannen([(1, 2),])) == Tannen([(2, 1),])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functor)  #196 (line in Coconut source)


def test_arrows() -> None:  #213 (line in Coconut source)
    # Tannen's static effects come before the arrow, so they can be seen without running it
    @_coconut_tco  #215 (line in Coconut source)
    def _coconut_lambda_1(d: T.Any):  #218 (line in Coconut source)
        if "age" in d:  #218 (line in Coconut source)
            return _coconut_tail_call_of(Just)(d["age"])  #218 (line in Coconut source)
        return nothing  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #215 (line in Coconut source)
                lambda: {"T": lambda: T})  #218 (line in Coconut source)



    ask_age = Tannen(  #215 (line in Coconut source)
        writer((  #216 (line in Coconut source)
                Kleisli(_coconut_lambda_1),  #218 (line in Coconut source)
                ["age",])))  #219 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def _coconut_lambda_2(x: T.Any):  #224 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x * 2)  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #223 (line in Coconut source)
        lambda: {"T": lambda: T})  #224 (line in Coconut source)



    both = (andThen)(ask_age, Tannen(  #223 (line in Coconut source)
        writer((Kleisli(_coconut_lambda_2), ["double",]))))  #224 (line in Coconut source)
    k, names = runWriter(runTannen(both))  #226 (line in Coconut source)
    assert names == ["age", "double"]  #227 (line in Coconut source)
    assert k.runKleisli({"age": 4}) == Just(8)  #228 (line in Coconut source)
    assert k.runKleisli({}) == nothing  #229 (line in Coconut source)
    assert (  #230 (line in Coconut source)
        runWriter(((andThen)(ask_age, str)).runTannen)[0].runKleisli({"age": 4})  #231 (line in Coconut source)
        == Just("4"))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrows)  #213 (line in Coconut source)


def test_biap() -> None:  #236 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Biap((Sum(1), Sum(2))), Biap((Sum(3), Sum(4)))) == Biap((Sum(4), Sum(6)))  #237 (line in Coconut source)


# Divisible:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_biap)  #236 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    User = _coconut.TypeAliasType("User", '(_coconut.typing.Tuple[str, int])')  # type: _coconut.typing.TypeAlias  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    User = _coconut_type_alias('User', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #242 (line in Coconut source)



@_coconut_tco  #245 (line in Coconut source)
def is_word(s: str) -> bool:  #245 (line in Coconut source)
    return _coconut_tail_call_of(s.isalpha)()  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_word)  #245 (line in Coconut source)


def test_divide() -> None:  #248 (line in Coconut source)
    valid = divide(ident, Predicate(is_word), Predicate((_coconut_complex_partial(_coconut.operator.ge, {1: 18}, 2, ()))))  #249 (line in Coconut source)
    assert [valid(u) for u in [("ann", 20), ("4nn", 20), ("ann", 2)]] == [  #250 (line in Coconut source)
        True, False, False]  #251 (line in Coconut source)
    by_age = divide(ident, conquer, defaultComparison)  #253 (line in Coconut source)
    assert [by_age(("a", x), ("b", y)) for x, y in [(1, 2), (2, 2), (2, 1)]] == [  #254 (line in Coconut source)
        LT(), EQ(), GT()]  #255 (line in Coconut source)
    by_both = divided(defaultComparison, contramap((lambda x: -x), defaultComparison))  #257 (line in Coconut source)
    assert list(sortBy(by_both.getComparison, [(1, 2), (0, 1), (1, 3)])) == [  #258 (line in Coconut source)
        (0, 1), (1, 3), (1, 2)]  #259 (line in Coconut source)
    same = divided(defaultEquivalence, Equivalence(lambda x, y: x % 2 == y % 2))  #261 (line in Coconut source)
    assert (  #262 (line in Coconut source)
        same(("a", 1), ("a", 3))  #263 (line in Coconut source)
        and not same(("a", 1), ("a", 2))  #264 (line in Coconut source)
        and not same(("a", 1), ("b", 1)))  #265 (line in Coconut source)
    encode = divided(Op(lambda x: [x,]), Op(lambda y: [y, y]))  #267 (line in Coconut source)
    assert encode((1, 2)) == [1, 2, 2]  #268 (line in Coconut source)
    assert liftD(len, Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ()))))("abc")  #269 (line in Coconut source)
    assert divided(Const([1,]), Const([2,])) == Const([1, 2])  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_divide)  #248 (line in Coconut source)


def test_conquer() -> None:  #273 (line in Coconut source)
    # (a placeholder until it's combined)
    p = Predicate(is_word)  #275 (line in Coconut source)
    assert divide(lambda x: (x, x), p, conquer)("a") and not divide(lambda x: (x, x), conquer, p)(  #276 (line in Coconut source)
        "1")  #277 (line in Coconut source)
    assert contramap(len, conquer) is conquer  #279 (line in Coconut source)
    assert divided(conquer, conquer) is conquer  #280 (line in Coconut source)
    assert (isinstance)(raised(lambda: divided(1, conquer)), TypeError)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conquer)  #273 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _split(x: _coconut.typing.Union[int, str]) -> Either[int, str]:  #284 (line in Coconut source)
    if (isinstance)(x, int):  #285 (line in Coconut source)
        return _coconut_tail_call_of(Left)(x)  #285 (line in Coconut source)
    return _coconut_tail_call_of(Right)(x)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #284 (line in Coconut source)


def test_choose() -> None:  #289 (line in Coconut source)
    p = choose(_split, Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), Predicate(is_word))  #290 (line in Coconut source)
    assert [p(x) for x in (1, -1, "a", "1")] == [True, False, True, False]  #291 (line in Coconut source)
    c = chosen(defaultComparison, defaultComparison)  #292 (line in Coconut source)
    cases = [  #293 (line in Coconut source)
        (Left(1), Left(2)),  #294 (line in Coconut source)
        (Left(3), Right(0)),  #295 (line in Coconut source)
        (Right(0), Left(3)),  #296 (line in Coconut source)
        (Right(2), Right(1))]  #297 (line in Coconut source)
    assert [c(x, y) for x, y in cases] == [LT(), LT(), GT(), GT()]  #299 (line in Coconut source)
    e = chosen(defaultEquivalence, defaultEquivalence)  #300 (line in Coconut source)
    assert e(Left(1), Left(1)) and not e(Left(1), Right(1)) and e(Right(1), Right(1))  #301 (line in Coconut source)
    assert chosen(Op(lambda x: [x,]), Op(str))(Left(1)) == [1,]  #302 (line in Coconut source)
    # nothing gets to lost, so it's never asked about
    assert choose(Left, Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), lost)(1)  #304 (line in Coconut source)
    assert choose(Right, lose(ident), Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))(1)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choose)  #289 (line in Coconut source)


def test_divisible_transformers() -> None:  #308 (line in Coconut source)
    p, q = Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), Predicate(is_word)  #309 (line in Coconut source)
    pair = (1, "a")  #310 (line in Coconut source)
    both = divided(Compose([p,]), Compose([q, contramap(str.upper, q)]))  #311 (line in Coconut source)
    assert [r(pair) for r in both.getCompose] == [True, True]  #312 (line in Coconut source)
    assert divided(FPair(p, p), FPair(q, q)).left(pair)  #313 (line in Coconut source)
    assert divided(Backwards(p), Backwards(q)).forwards(pair)  #314 (line in Coconut source)
    assert divided(IdentityT(p), IdentityT(q)).runIdentityT(pair)  #315 (line in Coconut source)
    least = divided(ReaderT(lambda n: Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: n}, 2, ())))), ReaderT(const(q)))  #316 (line in Coconut source)
    assert runReaderT(least, 0)(pair) and not runReaderT(least, 1)(pair)  #317 (line in Coconut source)
    assert runReaderT(chosen(ReaderT(lambda n: Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: n}, 2, ())))), lost), 0)(Left(1))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_divisible_transformers)  #308 (line in Coconut source)


def test_contravariant_compose() -> None:  #321 (line in Coconut source)
    fc = ComposeFC([Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), Predicate((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())))])  #322 (line in Coconut source)
    assert [p(3) for p in contramap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), fc).getComposeFC] == [True, False]  #323 (line in Coconut source)
    assert (  #324 (line in Coconut source)
        [p((3, "a")) for p in divided(fc, ComposeFC([Predicate(is_word),])).getComposeFC]  #325 (line in Coconut source)
        == [True, False])  #326 (line in Coconut source)
    cf = ComposeCF(Predicate(lambda xs: sum(xs) > 5))  #328 (line in Coconut source)
    assert contramap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), cf).getComposeCF([1, 2, 3]) and not cf.getComposeCF([1, 2])  #329 (line in Coconut source)
    both = divided(cf, ComposeCF(Predicate(lambda xs: "".join(xs) == "ab")))  #330 (line in Coconut source)
    assert both.getComposeCF([(3, "a"), (4, "b")]) and not both.getComposeCF(  #331 (line in Coconut source)
        [(3, "b"), (4, "a")])  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_contravariant_compose)  #321 (line in Coconut source)
