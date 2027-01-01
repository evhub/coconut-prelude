#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfa02b80e

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_control.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Control.* modules."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.types import Left  #5 (line in Coconut source)
from prelude.base.types import Right  #5 (line in Coconut source)
from prelude.base.types import ErrorCall  #5 (line in Coconut source)
from prelude.base.classes import ByType  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import asTypeOf  #6 (line in Coconut source)
from prelude.base.foldable import mapM  #7 (line in Coconut source)
from prelude.base.foldable import mapM_  #7 (line in Coconut source)
from prelude.base.foldable import sequence  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.io import ioError  #8 (line in Coconut source)
from prelude.base.io import userError  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.util import curried  #11 (line in Coconut source)
from prelude.Control.Monad import when  #12 (line in Coconut source)
from prelude.Control.Monad import unless  #12 (line in Coconut source)
from prelude.Control.Monad import forever  #12 (line in Coconut source)
from prelude.Control.Monad import replicateM  #12 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #12 (line in Coconut source)
from prelude.Control.Monad import filterM  #12 (line in Coconut source)
from prelude.Control.Monad import foldM  #12 (line in Coconut source)
from prelude.Control.Monad import foldM_  #12 (line in Coconut source)
from prelude.Control.Monad import zipWithM  #12 (line in Coconut source)
from prelude.Control.Monad import zipWithM_  #12 (line in Coconut source)
from prelude.Control.Monad import mapAndUnzipM  #12 (line in Coconut source)
from prelude.Control.Monad import mfilter  #12 (line in Coconut source)
from prelude.Control.Monad import liftM3  #12 (line in Coconut source)
from prelude.Control.Monad import guard  #12 (line in Coconut source)
from prelude.Control.Monad.State import State  #28 (line in Coconut source)
from prelude.Control.Monad.State import state  #28 (line in Coconut source)
from prelude.Control.Monad.State import runState  #28 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #28 (line in Coconut source)
from prelude.Control.Monad.State import execState  #28 (line in Coconut source)
from prelude.Control.Monad.State import get  #28 (line in Coconut source)
from prelude.Control.Monad.State import put  #28 (line in Coconut source)
from prelude.Control.Monad.State import modify  #28 (line in Coconut source)
from prelude.Control.Monad.State import gets  #28 (line in Coconut source)
from prelude.Control.Monad.State import withState  #28 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #40 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #40 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #40 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #40 (line in Coconut source)
from prelude.Control.Monad.Reader import reader  #40 (line in Coconut source)
from prelude.Control.Monad.Writer import Writer  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import execWriter  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import writer  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import listen  #41 (line in Coconut source)
from prelude.Control.Monad.Writer import censor  #41 (line in Coconut source)
from prelude.Control.Applicative import ZipList  #50 (line in Coconut source)
from prelude.Control.Applicative import liftA2  #50 (line in Coconut source)
from prelude.Control.Applicative import Identity  #50 (line in Coconut source)
from prelude.Control.Exception import catch  #51 (line in Coconut source)
from prelude.Control.Exception import handle  #51 (line in Coconut source)
from prelude.Control.Exception import try_  #51 (line in Coconut source)
from prelude.Control.Exception import tryJust  #51 (line in Coconut source)
from prelude.Control.Exception import throwIO  #51 (line in Coconut source)
from prelude.Control.Exception import evaluate  #51 (line in Coconut source)
from prelude.Control.Exception import bracket  #51 (line in Coconut source)
from prelude.Control.Exception import bracket_  #51 (line in Coconut source)
from prelude.Control.Exception import finally_  #51 (line in Coconut source)
from prelude.Control.Exception import onException  #51 (line in Coconut source)
from prelude.Control.Arrow import first  #63 (line in Coconut source)
from prelude.Control.Arrow import second  #63 (line in Coconut source)
from prelude.Control.Arrow import left  #63 (line in Coconut source)
from prelude.Control.Arrow import right  #63 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2a_U2a_U2a  #64 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U26_U26_U26  #64 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2b_U2b_U2b  #64 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U7c_U7c_U7c  #64 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #65 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #65 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #65 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #65 (line in Coconut source)
from prelude.tests.helpers import raised  #66 (line in Coconut source)


def test_Monad() -> None:  #69 (line in Coconut source)
    assert when(True, Just(1)) == Just(1)  #70 (line in Coconut source)
    assert (asTypeOf)(when(False, Just(1)), Just(0)) == Just(())  #71 (line in Coconut source)
    assert unless(False, nothing) == nothing  #72 (line in Coconut source)
    assert replicateM(2, [0, 1]) == [[0, 0], [0, 1], [1, 0], [1, 1]]  #73 (line in Coconut source)
    assert replicateM(3, Just(1)) == Just([1, 1, 1])  #74 (line in Coconut source)
    assert replicateM_(2, Just(1)) == Just(())  #75 (line in Coconut source)
    assert filterM(lambda _: [True, False], [1, 2]) == [[1, 2], [1,], [2,], []]  #76 (line in Coconut source)
    assert filterM(lambda x: Just(x > 1), [1, 2, 3]) == Just([2, 3])  #77 (line in Coconut source)
    assert foldM(lambda acc, x: Just(acc + x) if x > 0 else nothing, 0, [1, 2, 3]) == Just(  #78 (line in Coconut source)
        6)  #79 (line in Coconut source)
    assert (  #81 (line in Coconut source)
        foldM(lambda acc, x: Just(acc + x) if x > 0 else nothing, 0, [1, 0, 3]) == nothing)  #82 (line in Coconut source)
    assert foldM_(lambda acc, x: Just(acc + x), 0, [1,]) == Just(())  #84 (line in Coconut source)
    assert zipWithM(lambda x, y: Just(x + y), [1, 2], [3, 4]) == Just([4, 6])  #85 (line in Coconut source)
    assert zipWithM_(lambda x, y: Just(x + y), [1, 2], [3, 4]) == Just(())  #86 (line in Coconut source)
    assert mapAndUnzipM(lambda x: Just((x, x * 2)), [1, 2]) == Just(([1, 2], [2, 4]))  #87 (line in Coconut source)
    assert mfilter(lambda x: x > 1, Just(1)) == nothing  #88 (line in Coconut source)
    assert mfilter(lambda x: x > 1, Just(2)) == Just(2)  #89 (line in Coconut source)
    assert liftM3(lambda a, b, c: a + b + c, Just(1), Just(2), Just(3)) == Just(6)  #90 (line in Coconut source)
    assert (_coconut_op_U3e_U3e_U3e_U3d)([1, 2, 3], (lambda x: (_coconut_op_U3e_U3e_U3e)(guard(x != 2), [x,]))) == [1, 3]  #91 (line in Coconut source)
    try:  #92 (line in Coconut source)
        unIO(forever((_coconut_op_U3e_U3e_U3e_U3d)(pure(1), (lambda _: ioError(userError("stop"))))))  #93 (line in Coconut source)
    except OSError as err:  #94 (line in Coconut source)
        assert str(err) == "stop"  #95 (line in Coconut source)
    else:  #96 (line in Coconut source)
        assert False  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monad)  #69 (line in Coconut source)


def test_State() -> None:  #100 (line in Coconut source)
    counter = (_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), modify((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))), get), (lambda s: pure(s * 10)))  #101 (line in Coconut source)
    assert runState(counter, 1) == (40, 4)  #102 (line in Coconut source)
    assert execState(mapM_(lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), range(10**5)), 0) == sum(range(10**5))  #103 (line in Coconut source)
    assert runState(mapM(lambda x: state(lambda s: (x * s, s + 1)), [1, 2, 3]), 1) == (  #104 (line in Coconut source)
        [1, 4, 9], 4)  #105 (line in Coconut source)
    assert evalState(sequence([get, gets((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))]), 5) == [5, 6]  #107 (line in Coconut source)
    assert evalState((_coconut_op_U3e_U3e_U3e)(put(3), get), 0) == 3  #108 (line in Coconut source)
    assert runState(withState((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), get), 5) == (10, 10)  #109 (line in Coconut source)
    assert runState((asTypeOf)(pure(1), State(lambda s: (None, s))), "s") == (1, "s")  #110 (line in Coconut source)

    @do  #112 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "T": lambda: not TYPE_CHECKING and T})  #113 (line in Coconut source)
    def labelled(xs: str) -> T.Generator[T.Any, T.Any, T.Any]:  #113 (line in Coconut source)
        n = yield get  #114 (line in Coconut source)
        yield put(n + len(xs))  #115 (line in Coconut source)
        return [(n + i, x) for i, x in enumerate(xs)]  #116 (line in Coconut source)


    assert runState(labelled("ab"), 10) == ([(10, "a"), (11, "b")], 12)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_State)  #100 (line in Coconut source)


def test_Reader() -> None:  #121 (line in Coconut source)
    r = (_coconut_op_U3e_U3e_U3e_U3d)(ask, (lambda env: (_coconut_op_U3e_U3e_U3e_U3d)(local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), asks((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))), (lambda y: pure((env, y))))))  #122 (line in Coconut source)
    assert runReader(r, 10) == (10, 22)  #123 (line in Coconut source)
    assert runReader(reader((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), 1) == 2  #124 (line in Coconut source)
    assert runReader(mapM_(lambda _: ask, range(10**4)), 0) == ()  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Reader)  #121 (line in Coconut source)


def test_Writer() -> None:  #128 (line in Coconut source)
    assert runWriter((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(tell([1,]), tell([2,])), pure(3))) == (3, [1, 2])  #129 (line in Coconut source)
    assert execWriter(mapM_(lambda x: tell([x,]), range(5))) == [0, 1, 2, 3, 4]  #130 (line in Coconut source)
    assert runWriter(listen(tell("ab"))) == (((), "ab"), "ab")  #131 (line in Coconut source)
    assert runWriter(censor(str.upper, tell("ab"))) == ((), "AB")  #132 (line in Coconut source)

    @do  #134 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #135 (line in Coconut source)
    def logged(x: int) -> T.Generator[T.Any, T.Any, int]:  #135 (line in Coconut source)
        yield tell(["got " + show(x),])  #136 (line in Coconut source)
        y = yield writer((x * 2, ["doubled",]))  #137 (line in Coconut source)
        return y  #138 (line in Coconut source)


    assert runWriter(logged(5)) == (10, ["got 5", "doubled"])  #140 (line in Coconut source)
    assert show(Writer((1, "a"))) == 'Writer {runWriter = (1,"a")}'  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Writer)  #128 (line in Coconut source)


def test_Applicative() -> None:  #144 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(ZipList([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))]), ZipList([10, 20])) == ZipList([11, 40])  #145 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)(pure(curried((_coconut.operator.add))), ZipList([1, 2])), ZipList([10, 20, 30])) == ZipList(  #146 (line in Coconut source)
        [11, 22])  #147 (line in Coconut source)
    assert liftA2((_coconut.operator.add), ZipList([1, 2, 3]), pure(10)) == ZipList([11, 12, 13])  #149 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(ZipList([1,]), ZipList([5, 6, 7])) == ZipList([1, 6, 7])  #150 (line in Coconut source)
    assert show(ZipList([1,])) == "ZipList {getZipList = [1]}"  #151 (line in Coconut source)
    assert (_coconut_op_U3e_U3e_U3e_U3d)(Identity(1), (lambda x: pure(x + 1))) == Identity(2)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Applicative)  #144 (line in Coconut source)


def test_Exception() -> None:  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _coconut_lambda_0(e: ZeroDivisionError):  #157 (line in Coconut source)
        return _coconut_tail_call_of(pure)("div0")  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #156 (line in Coconut source)
        lambda: {"ZeroDivisionError": lambda: ZeroDivisionError})  #157 (line in Coconut source)



    assert (  #156 (line in Coconut source)
        unIO(catch(evaluate(_coconut_implicit_lambda(lambda _=None: 1 / 0)), _coconut_lambda_0))  #157 (line in Coconut source)
        == "div0")  #158 (line in Coconut source)
    try:  #160 (line in Coconut source)
        @_coconut_tco  #161 (line in Coconut source)
        def _coconut_lambda_1(e: KeyError):  #161 (line in Coconut source)
            return _coconut_tail_call_of(pure)("key")  #161 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"KeyError": lambda: KeyError})  #161 (line in Coconut source)



        unIO(catch(evaluate(_coconut_implicit_lambda(lambda _=None: 1 / 0)), _coconut_lambda_1))  #161 (line in Coconut source)
    except ZeroDivisionError:  #162 (line in Coconut source)
        pass  #163 (line in Coconut source)
    else:  #164 (line in Coconut source)
        assert False  #165 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _coconut_lambda_2(e: _coconut.typing.Union[ErrorCall, KeyError]):  #169 (line in Coconut source)
        return _coconut_tail_call_of(pure)("errcall")  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #166 (line in Coconut source)
                lambda: {"_coconut": lambda: _coconut, "ErrorCall": lambda: ErrorCall, "KeyError": lambda: KeyError})  #169 (line in Coconut source)



    assert (  #166 (line in Coconut source)
        unIO(  #167 (line in Coconut source)
            catch(  #168 (line in Coconut source)
                throwIO(ErrorCall("x")), _coconut_lambda_2))  #169 (line in Coconut source)
        == "errcall")  #172 (line in Coconut source)
    assert unIO(handle(lambda e: pure(str(e)), throwIO(ValueError("boom")))) == "boom"  #174 (line in Coconut source)
    assert unIO(try_(pure(1))) == Right(1)  #175 (line in Coconut source)
    assert (isinstance)(unIO(try_(evaluate(_coconut_implicit_lambda(lambda _=None: 1 / 0)))), Left)  #176 (line in Coconut source)
    assert (  #177 (line in Coconut source)
        unIO(  #178 (line in Coconut source)
            tryJust(  #179 (line in Coconut source)
                lambda e: Just("k") if (_coconut.isinstance)(e, KeyError) else nothing,  #180 (line in Coconut source)
                throwIO(KeyError())))  #181 (line in Coconut source)
        == Left("k"))  #184 (line in Coconut source)
    log: T.List[T.Any] = []  #186 (line in Coconut source)
    record = (lambda x: IO(_coconut_implicit_lambda(lambda _=None: log.append(x))))  # NOQA (recording the order of effects)  #187 (line in Coconut source)
    assert unIO(bracket(IO(_coconut_implicit_lambda(lambda _=None: 5)), lambda r: record(("release", r)), lambda r: pure(r * 2))) == 10  #188 (line in Coconut source)
    assert unIO(bracket_(record("before"), record("after"), pure(1))) == 1  #189 (line in Coconut source)
    try:  #190 (line in Coconut source)
        unIO(  #191 (line in Coconut source)
            (_coconut_complex_partial(onException, {1: record("onException")}, 2, ()))(  #193 (line in Coconut source)
            finally_(throwIO(KeyError()), record("finally"))))  #192 (line in Coconut source)
    except KeyError:  #195 (line in Coconut source)
        pass  #196 (line in Coconut source)
    assert log == [("release", 5), "before", "after", "finally", "onException"]  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Exception)  #155 (line in Coconut source)


def test_Arrow() -> None:  #200 (line in Coconut source)
    assert ((_coconut_op_U2a_U2a_U2a)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))((1, 2)) == (2, 4)  #201 (line in Coconut source)
    assert ((_coconut_op_U26_U26_U26)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(5) == (6, 10)  #202 (line in Coconut source)
    assert ((_coconut_op_U2b_U2b_U2b)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(Left(1)) == Left(2)  #203 (line in Coconut source)
    assert ((_coconut_op_U7c_U7c_U7c)(show, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(Left(3)) == "3"  #204 (line in Coconut source)
    assert ((_coconut_op_U7c_U7c_U7c)(show, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(Right(3)) == 4  #205 (line in Coconut source)
    assert first((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))((1, "a")) == (2, "a")  #206 (line in Coconut source)
    assert second(len)((1, "ab")) == (1, 2)  #207 (line in Coconut source)
    assert left((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))(Left(1)) == Left(2)  #208 (line in Coconut source)
    assert right((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))(Left(1)) == Left(1)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Arrow)  #200 (line in Coconut source)


def test_many_actions_of_a_monad_that_is_not_known_yet() -> None:  #212 (line in Coconut source)
    later = lambda x: ByType("later", lambda example: (asTypeOf)(pure(x), example))  #213 (line in Coconut source)
    numbers = mapM(later, range(5000)).__bind__(lambda xs: pure(sum(xs)))  #214 (line in Coconut source)
    assert unIO((asTypeOf)(numbers, IO(lambda: 0))) == sum(range(5000))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_actions_of_a_monad_that_is_not_known_yet)  #212 (line in Coconut source)


def test_a_partially_applied_handler_says_what_it_catches() -> None:  #218 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def handles(default: str, more: str, exc: ValueError) -> IO[str]:  #219 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(default + more + str(exc))  #220 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handles, None, lambda: {"str": lambda: str, "ValueError": lambda: ValueError, "IO": lambda: IO})  #219 (line in Coconut source)


    assert unIO(catch(throwIO(ValueError("!")), _coconut_partial(_coconut_partial(handles, "a"), "b"))) == "ab!"  #222 (line in Coconut source)
    assert ((_coconut.isinstance)(  #223 (line in Coconut source)
        raised(lambda: unIO(catch(throwIO(KeyError("x")), _coconut_partial(handles, "a", "b")))),  #224 (line in Coconut source)
        KeyError))  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_partially_applied_handler_says_what_it_catches)  #218 (line in Coconut source)
