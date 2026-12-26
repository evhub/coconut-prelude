#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fa3e28b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_lens3.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of Control.Lens: examples from lens's documentation, Reified, and Unsound."""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



from prelude import Just  #3 (line in Coconut source)
from prelude import nothing  #3 (line in Coconut source)
from prelude import Left  #3 (line in Coconut source)
from prelude import Right  #3 (line in Coconut source)
from prelude import liftA2  #3 (line in Coconut source)
from prelude import alt  #3 (line in Coconut source)
from prelude import mappend  #3 (line in Coconut source)
from prelude import ErrorCall  #3 (line in Coconut source)
from prelude.Control import Lens as L  #4 (line in Coconut source)
from prelude.Control.Lens import _1  #5 (line in Coconut source)
from prelude.Control.Lens import _2  #5 (line in Coconut source)
from prelude.Control.Lens import _3  #5 (line in Coconut source)
from prelude.Control.Lens import _Just  #5 (line in Coconut source)
from prelude.Control.Lens import both  #5 (line in Coconut source)
from prelude.Control.Lens import each  #5 (line in Coconut source)
from prelude.Control.Lens import traversed  #5 (line in Coconut source)
from prelude.Control.Lens import singular  #5 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #6 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e_U2e  #6 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f  #6 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #6 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e  #6 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2b_U7e  #6 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2a_U7e  #6 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3f_U7e  #15 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U3f_U7e  #15 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3f_U7e_U3d  #15 (line in Coconut source)
from prelude.Control.Lens.Reified import Getter  #16 (line in Coconut source)
from prelude.Control.Lens.Reified import Fold  #16 (line in Coconut source)
from prelude.Control.Lens.Reified import IndexedGetter  #16 (line in Coconut source)
from prelude.Control.Lens.Reified import IndexedFold  #16 (line in Coconut source)
from prelude.Control.Lens.Unsound import lensProduct  #17 (line in Coconut source)
from prelude.Control.Lens.Unsound import prismSum  #17 (line in Coconut source)
from prelude.Control.Lens.Unsound import adjoin  #17 (line in Coconut source)
from prelude.Control.Monad.State import runState  #18 (line in Coconut source)
from prelude.Data.Complex.Lens import _magnitude  #19 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #20 (line in Coconut source)
from prelude.Data.Vector.Lens import ordinals  #21 (line in Coconut source)
from prelude.tests.helpers import raised  #22 (line in Coconut source)


def test_singular():  #25 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(singular(traversed), 0))([]) == []  #26 (line in Coconut source)
    err = raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U5e_U2e)([], singular(traversed))))  #27 (line in Coconut source)
    assert (isinstance)(err, ErrorCall) and str(err) == "singular: empty traversal"  #28 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U5e_U2e_U2e)([], singular(traversed)))), ErrorCall)  #29 (line in Coconut source)
    # inside another traversal, some of which has a focus
    xss = [[], [1, 2], []]  #31 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(singular(traversed), traversed), (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))))(xss) == [[], [11, 2], []]  #32 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(singular(traversed), traversed), (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))))([[3,], []]) == [[13,], []]  #33 (line in Coconut source)



def test_head1_last1():  #36 (line in Coconut source)
    xs = NonEmpty(2, [3, 4])  #37 (line in Coconut source)
    assert (((_coconut_op_U2b_U7e)(  #38 (line in Coconut source)
        L.head1, 10))(xs) == NonEmpty(12, [3, 4])  #39 (line in Coconut source)
        and ((_coconut_op_U2b_U7e)(L.last1, 10))(xs) == NonEmpty(2, [3, 14]))  #40 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(xs, L.head1) == 2 and (_coconut_op_U5e_U2e)(xs, L.last1) == 4 and (_coconut_op_U5e_U2e)([7,], L.last1) == 7  #42 (line in Coconut source)
    assert L.first1Of(L.traverse1, xs) == 2 and L.maximum1Of(L.traverse1, xs) == 4  #43 (line in Coconut source)



def test_matching_():  #46 (line in Coconut source)
    assert L.matching_(_coconut_forward_compose(_Just, _2), ("x", Just(True))) == Right(True)  #47 (line in Coconut source)
    assert L.matching_(_coconut_forward_compose(_Just, _2), ("x", nothing)) == Left(("x", nothing))  #48 (line in Coconut source)
    assert (  #49 (line in Coconut source)
        L.matching_(traversed, "") == Left("")  #50 (line in Coconut source)
        and L.matching_(traversed, "xyz") == Right("x"))  #51 (line in Coconut source)
    assert (  #53 (line in Coconut source)
        L.matching_(_Just, Just(1)) == Right(1)  #54 (line in Coconut source)
        and L.matching(_Just, nothing) == Left(nothing))  #55 (line in Coconut source)



def test_operators():  #59 (line in Coconut source)
    s = (42, {"goodnight": "gracie"})  #60 (line in Coconut source)
    new = (42, {"goodnight": "gracie", "hello": "world"})  #61 (line in Coconut source)
    assert ((_coconut_op_U3c_U3f_U7e)(_coconut_forward_compose(L.at("hello"), _2), "world"))(s) == ("world", new)  #62 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U3f_U7e)(_coconut_forward_compose(L.at("hello"), _2), "world"))(s) == (nothing, new)  #63 (line in Coconut source)
    assert runState((_coconut_op_U3c_U3f_U7e_U3d)(_1, 3), (nothing, 0)) == (3, (Just(3), 0))  #64 (line in Coconut source)
    assert L.storing(_2, "world", ("hello", "there")) == ("hello", "world")  #65 (line in Coconut source)



def test_types():  #68 (line in Coconut source)
    assert (  #69 (line in Coconut source)
        (L.toListOf)(ordinals([1, 3, 2, 5, 9, 10, 1, 99]), (tuple)(range(2, 41, 2)))  #70 (line in Coconut source)
        == [4, 8, 6, 12, 20, 22])  #71 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(ordinals([3, 0]), 10))(tuple(range(5))) == (0, 1, 2, 30, 4)  #73 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(_magnitude, 2))(complex(10, 20)) == complex(20, 40)  #74 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_magnitude, 2))(0j) == 2  #75 (line in Coconut source)



def test_Getter():  #78 (line in Coconut source)
    size = Getter(_coconut_forward_compose(L.to(len), _1))  #79 (line in Coconut source)
    pair = liftA2((_coconut_comma_op), Getter(_2), size)  #80 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(("hello", "world"), pair.runGetter) == ("world", 5)  #81 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(("ab", 1), fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), size).runGetter) == 4  #82 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(("ab", 1), (size.__bind__(lambda n: Getter(_coconut_forward_compose(L.to((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ()))), _2)))).runGetter) == 3  #83 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(("ab", "c"), ((mappend)(Getter(_1), Getter(_2))).runGetter) == "abc"  #84 (line in Coconut source)



def test_Fold():  #87 (line in Coconut source)
    xs = ("hello", "world")  #88 (line in Coconut source)
    pairs = liftA2((_coconut_comma_op), Fold(_2), Fold(both))  #89 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(xs, pairs.runFold) == [("world", "hello"), ("world", "world")]  #90 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(xs, ((alt)(Fold(_2), Fold(_1))).runFold) == ["world", "hello"]  #91 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(xs, (Fold(both).__bind__(lambda s: Fold(L.to(const(len(s)))))).runFold) == [5, 5]  #92 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(xs, Fold.__empty__().runFold) == []  #93 (line in Coconut source)
    # (an infinite one is fine, too)
    assert (_coconut_op_U5e_U3f)(count(), ((alt)(Fold(L.folded), Fold(L.folded))).runFold) == Just(0)  #95 (line in Coconut source)



def test_indexed():  #98 (line in Coconut source)
    getter = (fmap)(str, IndexedGetter(L.ito(lambda xs: (len(xs), xs[0]))))  #99 (line in Coconut source)
    assert L.iview(getter.runIndexedGetter, [5, 6]) == (2, "5")  #100 (line in Coconut source)
    fold = (fmap)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), IndexedFold(L.ifolded))  #101 (line in Coconut source)
    assert (  #102 (line in Coconut source)
        L.itoListOf(((mappend)(fold, fold)).runIndexedFold, [1, 2]) == [(0, 2), (1, 4)] * 2)  #103 (line in Coconut source)



def test_Unsound():  #107 (line in Coconut source)
    ends = lensProduct(_1, _3)  #108 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)((1, 2, 3), ends) == (1, 3) and ((_coconut_op_U2e_U7e)(ends, (4, 5)))((1, 2, 3)) == (4, 2, 5)  #109 (line in Coconut source)
    # (which isn't a lawful lens if they overlap)
    same = lensProduct(_1, _1)  #111 (line in Coconut source)
    assert (L.view)(same, ((_coconut_op_U2e_U7e)(same, (1, 2)))((3, "x"))) == (2, 2)  #112 (line in Coconut source)
    either_ = prismSum(L._Left, L._Right)  #113 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(Left(1), either_) == Just(Left(1)) and (_coconut_op_U5e_U3f)(Right(1), either_) == Just(Right(1))  #114 (line in Coconut source)
    assert L.review(either_, Right(2)) == Right(2)  #115 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)((1, (2, 3), 4), adjoin(_1, _coconut_forward_compose(each, _2))) == [1, 2, 3]  #116 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(adjoin(_1, _coconut_forward_compose(each, _2)), 2))((1, (2, 3), 4)) == (2, (4, 6), 4)  #117 (line in Coconut source)
