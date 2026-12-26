#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8592ccd4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_semigroupoids.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""The semigroupoids, keys, and pointed packages."""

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

import prelude.Data.Key as Key  #5 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import fmap  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude.Control.Arrow import first  #7 (line in Coconut source)
from prelude.Control.Category import andThen  #8 (line in Coconut source)
from prelude.Data.Bifunctor.Apply import biap1  #9 (line in Coconut source)
from prelude.Data.Bifunctor.Apply import bilift2  #9 (line in Coconut source)
from prelude.Data.Copointed import copoint  #10 (line in Coconut source)
from prelude.Data.Functor.Alt import alt1  #11 (line in Coconut source)
from prelude.Data.Functor.Alt import optional  #11 (line in Coconut source)
from prelude.Data.Functor.Apply import MaybeApply  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import ap1  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import ap1Flipped  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import ap1Left  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import ap1Right  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import apMaybe  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import liftF2  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import liftF3  #12 (line in Coconut source)
from prelude.Data.Functor.Apply import maybeAp  #12 (line in Coconut source)
from prelude.Data.Functor.Alt import _coconut_op_U3c_U21_U3e  #23 (line in Coconut source)
from prelude.Data.Functor.Bind import apDefault  #24 (line in Coconut source)
from prelude.Data.Functor.Bind import bind1  #24 (line in Coconut source)
from prelude.Data.Functor.Bind import join1  #24 (line in Coconut source)
from prelude.Data.Functor.Bind import kleisli1  #24 (line in Coconut source)
from prelude.Data.Functor.Bind import kleisli1Flipped  #24 (line in Coconut source)
from prelude.Data.Functor.Bind import returning  #24 (line in Coconut source)
from prelude.Data.Functor.Bind import _coconut_op_U3e_U3e_U2d  #32 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #33 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #34 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Predicate  #35 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Conclude import concluded  #36 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Decide import decide  #37 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Decide import decided  #37 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divise import divise  #38 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divise import divised  #38 (line in Coconut source)
from prelude.Data.Functor.Extend import duplicated  #39 (line in Coconut source)
from prelude.Data.Functor.Extend import extended  #39 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #40 (line in Coconut source)
from prelude.Data.Functor.Plus import psum  #41 (line in Coconut source)
from prelude.Data.Functor.Plus import zero  #41 (line in Coconut source)
from prelude.Data.Groupoid import inv  #42 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #43 (line in Coconut source)
from prelude.Data.IORef import newIORef  #43 (line in Coconut source)
from prelude.Data.IORef import readIORef  #43 (line in Coconut source)
from prelude.Data.Isomorphism import Iso  #44 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #45 (line in Coconut source)
from prelude.Data.Monoid import Sum  #46 (line in Coconut source)
from prelude.Data.Pointed import point  #47 (line in Coconut source)
from prelude.Data.Semigroup.Bifoldable import bitraverse1_  #48 (line in Coconut source)
from prelude.Data.Semigroup.Bitraversable import bisequence1  #49 (line in Coconut source)
from prelude.Data.Semigroup.Bitraversable import bitraverse1  #49 (line in Coconut source)
from prelude.Data.Semigroup.Foldable import asum1  #50 (line in Coconut source)
from prelude.Data.Semigroup.Foldable import for1_  #50 (line in Coconut source)
from prelude.Data.Semigroup.Foldable import intercalateMap1  #50 (line in Coconut source)
from prelude.Data.Semigroup.Foldable import traverse1_  #50 (line in Coconut source)
from prelude.Data.Semigroup.Traversable import sequence1  #51 (line in Coconut source)
from prelude.Data.Semigroup.Traversable import traverse1  #51 (line in Coconut source)
from prelude.Data.Semigroup.Traversable import traverse1Maybe  #51 (line in Coconut source)
from prelude.Data.Semigroupoid import Semi  #52 (line in Coconut source)
from prelude.Data.Semigroupoid import WrapCategory  #52 (line in Coconut source)
from prelude.Data.Semigroupoid import o  #52 (line in Coconut source)
from prelude.Data.Semigroupoid.Dual import Dual  #53 (line in Coconut source)
from prelude.Data.Semigroupoid.Static import Static  #54 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #55 (line in Coconut source)
from prelude.Data.Tree import Node  #56 (line in Coconut source)
from prelude.base.do_notation import do  #57 (line in Coconut source)
from prelude.tests.helpers import raised  #58 (line in Coconut source)


def test_apply() -> None:  #61 (line in Coconut source)
    xs = {"a": 1, "b": 2}  #62 (line in Coconut source)
    ys = {"b": 3, "c": 4}  #63 (line in Coconut source)
    assert liftF2((_coconut.operator.add), xs, ys) == {"b": 5}  #64 (line in Coconut source)
    assert ap1({"a": _coconut_partial((_coconut.operator.add), 1), "z": _coconut_partial((_coconut.operator.add), 2)}, xs) == {"a": 2}  #65 (line in Coconut source)
    assert ap1Right(xs, ys) == {"b": 3}  #66 (line in Coconut source)
    assert ap1Left(xs, ys) == {"b": 2}  #67 (line in Coconut source)
    assert ap1Flipped(xs, {"a": str}) == {"a": "1"}  #68 (line in Coconut source)
    assert liftF3(lambda x, y, z: x + y + z, xs, ys, {"b": 10}) == {"b": 15}  #69 (line in Coconut source)
    assert liftF2((_coconut.operator.add), [1, 2], [10, 20]) == [11, 21, 12, 22]  #70 (line in Coconut source)
    assert liftF2((_coconut.operator.add), Just(1), nothing) == nothing  #71 (line in Coconut source)
    assert apMaybe({"a": _coconut_partial((_coconut.operator.add), 1)}, MaybeApply(Right(5))) == {"a": 6}  #72 (line in Coconut source)
    assert apMaybe({"a": _coconut_partial((_coconut.operator.add), 1)}, MaybeApply(Left(xs))) == {"a": 2}  #73 (line in Coconut source)
    assert maybeAp(MaybeApply(Right(_coconut_partial((_coconut.operator.add), 1))), xs) == {"a": 2, "b": 3}  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_apply)  #61 (line in Coconut source)


def test_alt() -> None:  #77 (line in Coconut source)
    assert (_coconut_op_U3c_U21_U3e)(Left("no"), Right(1)) == Right(1)  #78 (line in Coconut source)
    assert (_coconut_op_U3c_U21_U3e)(Right(1), Right(2)) == Right(1)  #79 (line in Coconut source)
    assert (_coconut_op_U3c_U21_U3e)({"a": 1}, {"a": 2, "b": 3}) == {"a": 1, "b": 3}  #80 (line in Coconut source)
    assert (_coconut_op_U3c_U21_U3e)(nothing, Just(1)) == Just(1)  #81 (line in Coconut source)
    assert alt1([1,], [2,]) == [1, 2]  #82 (line in Coconut source)
    assert alt1(NonEmpty(1, []), NonEmpty(2, [])) == NonEmpty(1, [2,])  #83 (line in Coconut source)
    assert optional(Just(1)) == Just(Just(1))  #84 (line in Coconut source)
    assert psum([nothing, Just(1), Just(2)]) == Just(1)  #85 (line in Coconut source)
    assert psum([]) == zero  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alt)  #77 (line in Coconut source)


def test_bind() -> None:  #89 (line in Coconut source)
    xs = {"a": 1, "b": 2}  #90 (line in Coconut source)
    assert (_coconut_op_U3e_U3e_U2d)(xs, (lambda x: {"a": x + 1})) == {"a": 2}  #91 (line in Coconut source)
    assert join1({"a": {"a": 1}, "b": {"a": 2}}) == {"a": 1}  #92 (line in Coconut source)
    assert bind1([1, 2], lambda x: [x, x]) == [1, 1, 2, 2]  #93 (line in Coconut source)
    assert kleisli1((lambda x: [x, x + 1]), (lambda y: [y * 2,]))(1) == [2, 4]  #94 (line in Coconut source)
    assert kleisli1Flipped((lambda y: [y * 2,]), (lambda x: [x, x + 1]))(1) == [2, 4]  #95 (line in Coconut source)
    assert apDefault({"a": str}, xs) == {"a": "1"}  #96 (line in Coconut source)
    assert returning(xs, str) == {"a": "1", "b": "2"}  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bind)  #89 (line in Coconut source)


def test_extend() -> None:  #100 (line in Coconut source)
    assert extended(sum, [1, 2, 3]) == [6, 5, 3]  #101 (line in Coconut source)
    assert extended(sum, []) == []  #102 (line in Coconut source)
    assert duplicated("ab") == ["ab", "b"] or duplicated("ab") == ("ab", "b")  #103 (line in Coconut source)
    assert extended((lambda m: m), Just(1)) == Just(Just(1))  #104 (line in Coconut source)
    assert duplicated(nothing) == nothing  #105 (line in Coconut source)
    assert duplicated(Left(1)) == Left(1)  #106 (line in Coconut source)
    assert extended((lambda ne: ne.head), NonEmpty(1, [2,])) == NonEmpty(1, [2,])  #107 (line in Coconut source)
    assert extended((lambda f: f("b")), (lambda s: s + "!"))("a") == "ab!"  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extend)  #100 (line in Coconut source)


def test_contravariant() -> None:  #111 (line in Coconut source)
    positive = Predicate(lambda x: x > 0)  #112 (line in Coconut source)
    short = Predicate(lambda s: len(s) < 3)  #113 (line in Coconut source)
    assert divised(positive, short).getPredicate((1, "ab"))  #114 (line in Coconut source)
    assert not divise((lambda x: (x, str(x))), positive, short).getPredicate(1234)  #115 (line in Coconut source)
    assert decided(positive, short).getPredicate(Right("ab"))  #116 (line in Coconut source)
    assert not decide(  #117 (line in Coconut source)
        (lambda x: Left(x) if x < 0 else Right(str(x))), positive, short  #118 (line in Coconut source)
        ).getPredicate(-1)  #119 (line in Coconut source)
    assert decide((lambda x: Right(x)), concluded, positive).getPredicate(1)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_contravariant)  #111 (line in Coconut source)


def test_semigroup_folds() -> None:  #123 (line in Coconut source)
    assert intercalateMap1(", ", str, [1, 2, 3]) == "1, 2, 3"  #124 (line in Coconut source)
    assert asum1([nothing, Just(1), Just(2)]) == Just(1)  #125 (line in Coconut source)
    assert asum1([Left(1), Left(2)]) == Left(2)  #126 (line in Coconut source)
    assert traverse1_((lambda x: {"a": x, x: x}), ["b", "c"]) == {"a": ()}  #127 (line in Coconut source)
    assert isinstance(raised(lambda: traverse1_(Just, [])), Exception)  #128 (line in Coconut source)

    @do  #130 (line in Coconut source)
    async def program() -> IO[T.Any]:  #131 (line in Coconut source)
        seen = await newIORef([])  #132 (line in Coconut source)
        note: T.Any = lambda x: modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))  #133 (line in Coconut source)
        await for1_([1, 2], note)  #134 (line in Coconut source)
        await bitraverse1_(note, (lambda y: note(y * 10)), (3, 4))  #135 (line in Coconut source)
        return readIORef(seen)  #136 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #130 (line in Coconut source)


    assert unIO(program()) == [1, 2, 3, 40]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semigroup_folds)  #123 (line in Coconut source)


def test_semigroup_traversals() -> None:  #141 (line in Coconut source)
    shown = traverse1((lambda x: {"plain": x, "loud": x.upper()}), ["a", "b"])  #142 (line in Coconut source)
    assert shown == {"plain": ["a", "b"], "loud": ["A", "B"]}  #143 (line in Coconut source)
    assert sequence1(NonEmpty({"a": 1, "b": 2}, [{"a": 3},])) == {"a": NonEmpty(1, [3,])}  #144 (line in Coconut source)
    assert traverse1(Just, (1, 2)) == Just((1, 2))  #145 (line in Coconut source)
    assert traverse1Maybe(Just, []) == MaybeApply(Right([]))  #146 (line in Coconut source)
    assert traverse1Maybe(Just, [1,]) == MaybeApply(Left(Just([1,])))  #147 (line in Coconut source)
    assert isinstance(raised(lambda: traverse1(Just, [])), Exception)  #148 (line in Coconut source)
    assert bitraverse1((lambda x: {"k": x}), (lambda y: {"k": -y, "j": y}), (1, 2)) == {  #149 (line in Coconut source)
        "k": (1, -2)}  #150 (line in Coconut source)
    assert bisequence1(Left(Just(1))) == Just(Left(1))  #152 (line in Coconut source)
    assert biap1((_coconut_partial((_coconut.operator.add), 1), str), (1, 2)) == (2, "2")  #153 (line in Coconut source)
    assert bilift2((_coconut.operator.add), (_coconut.operator.mul), (1, 2), (3, 4)) == (4, 8)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semigroup_traversals)  #141 (line in Coconut source)


def test_semigroupoids() -> None:  #157 (line in Coconut source)
    assert o((2, 3), (1, 2)) == (1, 3)  #158 (line in Coconut source)
    assert o(str, _coconut_partial((_coconut.operator.add), 1))(1) == "2"  #159 (line in Coconut source)
    assert o(Const(1), Const(2)) == Const(2)  #160 (line in Coconut source)
    assert o(Tagged(1), Tagged(2)) == Tagged(1)  #161 (line in Coconut source)
    assert o(Semi("a"), Semi("b")) == Semi("ab")  #162 (line in Coconut source)
    assert o(WrapCategory(str), WrapCategory(_coconut_partial((_coconut.operator.add), 1))).unwrapCategory(1) == "2"  #163 (line in Coconut source)
    assert o(Dual(_coconut_partial((_coconut.operator.add), 1)), Dual(_coconut_partial((_coconut.operator.mul), 2))).getDual(5) == 12  #164 (line in Coconut source)

    celsius = Iso((lambda f: (f - 32) / 2), (lambda c: c * 2 + 32))  #166 (line in Coconut source)
    assert inv(celsius).embed(100) == 232  #167 (line in Coconut source)
    both = (andThen)(celsius, Iso(str, float))  #168 (line in Coconut source)
    assert both.embed(232) == "100.0"  #169 (line in Coconut source)
    assert both.project("100.0") == 232  #170 (line in Coconut source)
    assert inv(Dual(celsius)).getDual.embed(100) == 232  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_semigroupoids)  #157 (line in Coconut source)


def test_static() -> None:  #174 (line in Coconut source)
    either_way = Static([_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 2)])  #175 (line in Coconut source)
    assert [f(5) for f in ((andThen)(either_way, Static([str,]))).runStatic] == ["6", "10"]  #176 (line in Coconut source)
    assert [f((5, "x")) for f in first(either_way).runStatic] == [(6, "x"), (10, "x")]  #177 (line in Coconut source)
    assert [f(5) for f in fmap(str, either_way).runStatic] == ["6", "10"]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #174 (line in Coconut source)


def test_pointed() -> None:  #181 (line in Coconut source)
    assert point(list, 1) == [1,]  #182 (line in Coconut source)
    assert point("abc", "d") == "d"  #183 (line in Coconut source)
    assert point(frozenset, 1) == frozenset({1})  #184 (line in Coconut source)
    assert point(Sum, 1) == Sum(1)  #185 (line in Coconut source)
    assert point(nothing, 1) == Just(1)  #186 (line in Coconut source)
    assert copoint(NonEmpty(1, [2,])) == 1  #187 (line in Coconut source)
    assert copoint(("key", 5)) == 5  #188 (line in Coconut source)
    assert copoint(Node(1, [])) == 1  #189 (line in Coconut source)
    assert copoint(Sum(3)) == 3  #190 (line in Coconut source)
    assert copoint(Compose(Identity(Sum(1)))) == 1  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pointed)  #181 (line in Coconut source)


tree: T.Any = Node("a", [Node("b", []), Node("c", [Node("d", []),])])  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


def test_keys() -> None:  #197 (line in Coconut source)
    assert Key.mapWithKey(lambda k, x: k + x, {"a": "b"}) == {"a": "ab"}  #198 (line in Coconut source)
    assert Key.keyed("ab") == [(0, "a"), (1, "b")] or Key.keyed("ab") == (  #199 (line in Coconut source)
        (0, "a"), (1, "b"))  #200 (line in Coconut source)
    assert Key.mapWithKey(lambda k, x: (k, x), str)(1) == (1, "1")  #202 (line in Coconut source)
    assert Key.lookup("a", {"a": 1}) == Just(1)  #203 (line in Coconut source)
    assert Key.lookup("b", {"a": 1}) == nothing  #204 (line in Coconut source)
    assert Key.lookup(1, [5, 6]) == Just(6)  #205 (line in Coconut source)
    assert Key.lookup(-1, [5, 6]) == nothing  #206 (line in Coconut source)
    assert Key.lookup((1, 0), tree) == Just("d")  #207 (line in Coconut source)
    assert Key.lookup((), tree) == Just("a")  #208 (line in Coconut source)
    assert Key.lookup((5, 0), tree) == nothing  #209 (line in Coconut source)
    assert Key.lookup((), Just(1)) == Just(1)  #210 (line in Coconut source)
    assert Key.index(tree, (0,)) == "b"  #211 (line in Coconut source)
    assert isinstance(raised(lambda: Key.index([], 0)), Exception)  #212 (line in Coconut source)
    assert Key.lookupDefault(3, _coconut_partial((_coconut.operator.add), 1)) == Just(4)  #213 (line in Coconut source)
    assert Key.adjust(str.upper, (1,), tree) == Node(  #214 (line in Coconut source)
        "a", [Node("b", []), Node("C", [Node("d", []),])])  #215 (line in Coconut source)
    assert Key.adjust(_coconut_partial((_coconut.operator.add), 1), "z", {"a": 1}) == {"a": 1}  #217 (line in Coconut source)
    assert Key.replace(0, 9, [1, 2]) == [9, 2]  #218 (line in Coconut source)
    assert [Key.replace(0, 9, _coconut_partial((_coconut.operator.add), 1))(x) for x in (0, 1)] == [9, 2]  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys)  #197 (line in Coconut source)


def test_zips() -> None:  #222 (line in Coconut source)
    assert Key.zipWithKey(lambda k, x, y: k * (x + y), [1, 2, 3], [10, 20]) == [0, 22]  #223 (line in Coconut source)
    assert Key.zipWith((_coconut.operator.add), {"a": 1, "b": 2}, {"b": 3}) == {"b": 5}  #224 (line in Coconut source)
    assert Key.zip((1, 2), "ab") == ((1, "a"), (2, "b"))  #225 (line in Coconut source)
    assert Key.zip(NonEmpty(1, [2, 3]), NonEmpty(4, [5,])) == NonEmpty((1, 4), [(2, 5),])  #226 (line in Coconut source)
    assert Key.zipWith((_coconut.operator.add), tree, Node("x", [Node("y", []),])) == Node(  #227 (line in Coconut source)
        "ax", [Node("by", []),])  #228 (line in Coconut source)
    assert Key.zipWith((_coconut.operator.add), Just(1), Just(2)) == Just(3)  #230 (line in Coconut source)
    assert Key.zipWith((_coconut.operator.add), _coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 2))(5) == 16  #231 (line in Coconut source)
    assert Key.zap([str, _coconut_partial((_coconut.operator.add), 1)], [1, 2]) == ["1", 3]  #232 (line in Coconut source)
    assert Key.zapWithKey([lambda k, x: (k, x),], "a") == [(0, "a"),]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zips)  #222 (line in Coconut source)


def test_keyed_folds() -> None:  #236 (line in Coconut source)
    xs = {"a": 1, "b": 2}  #237 (line in Coconut source)
    assert Key.toKeyedList(xs) == [("a", 1), ("b", 2)]  #238 (line in Coconut source)
    assert Key.foldMapWithKey(lambda k, x: k * x, xs) == "abb"  #239 (line in Coconut source)
    assert Key.foldrWithKey(lambda k, x, acc: [(k, x), *acc], [], xs) == [  #240 (line in Coconut source)
        ("a", 1), ("b", 2)]  #241 (line in Coconut source)
    assert Key.foldlWithKey(lambda acc, k, x: [*acc, (k, x)], [], xs) == [  #243 (line in Coconut source)
        ("a", 1), ("b", 2)]  #244 (line in Coconut source)
    assert Key.foldlWithKeyM(lambda acc, k, x: Just(acc + k * x), "", xs) == Just("abb")  #246 (line in Coconut source)
    assert Key.findWithKey(lambda _, x: x > 1, xs) == Just(2)  #247 (line in Coconut source)
    assert Key.anyWithKey(lambda k, _: k == "b", xs)  #248 (line in Coconut source)
    assert not Key.allWithKey(lambda k, _: k == "b", xs)  #249 (line in Coconut source)
    assert Key.concatMapWithKey(lambda k, x: [k,] * x, xs) == ["a", "b", "b"]  #250 (line in Coconut source)
    assert Key.traverseWithKey(lambda k, x: Just(k * x), xs) == Just({"a": "a", "b": "bb"})  #251 (line in Coconut source)
    assert Key.mapAccumWithKeyL(lambda k, acc, x: (acc + x, k), 0, xs) == (  #252 (line in Coconut source)
        3, {"a": "a", "b": "b"})  #253 (line in Coconut source)
    assert Key.foldMapWithKey1(lambda k, x: k * x, xs) == "abb"  #255 (line in Coconut source)
    assert Key.traverseWithKey1(lambda i, x: {"k": (i, x)}, ["a",]) == {"k": [(0, "a"),]}  #256 (line in Coconut source)
    assert Key.traverseWithKey1_(lambda i, x: {"k": (i, x)}, ["a",]) == {"k": ()}  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keyed_folds)  #236 (line in Coconut source)
