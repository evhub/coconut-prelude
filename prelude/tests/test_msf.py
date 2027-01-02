#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9826b404

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_msf.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Data.MonadicStreamFunction and Control.Monad.Trans.MSF (dunai)."""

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

from prelude.base.classes import alt  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.num import exp  #8 (line in Coconut source)
from prelude.base.num import sin  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Arrow import left  #10 (line in Coconut source)
from prelude.Control.Arrow import loop  #10 (line in Coconut source)
from prelude.Control.Arrow import second  #10 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U26_U26_U26  #10 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2a_U2a_U2a  #10 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U7c_U7c_U7c  #10 (line in Coconut source)
from prelude.Control.Arrow.Util import constantly  #13 (line in Coconut source)
from prelude.Control.Arrow.Util import elementwise  #13 (line in Coconut source)
from prelude.Control.Arrow.Util import elementwise2  #13 (line in Coconut source)
from prelude.Control.Category import andThen  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Monad.Trans.MSF")  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF import *  # NOQA (all of it is tested)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.List import mapMSF  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.List import sequenceS  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.List import widthFirst  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.RWS import runRWSS  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.RWS import rwsS  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #18 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #19 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #19 (line in Coconut source)
from prelude.Data.IORef import IORef  #20 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #20 (line in Coconut source)
from prelude.Data.IORef import newIORef  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #20 (line in Coconut source)
import prelude.Data.MonadicStreamFunction as M  #21 (line in Coconut source)
from prelude.Data.MonadicStreamFunction import MSF  #22 (line in Coconut source)
from prelude.Data.MonadicStreamFunction import arrM  #22 (line in Coconut source)
from prelude.Data.MonadicStreamFunction import constM  #22 (line in Coconut source)
from prelude.Data.MonadicStreamFunction import embed  #22 (line in Coconut source)
from prelude.Data.MonadicStreamFunction import _coconut_op_U5e_U3e_U3e_U3e  #22 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Async import concatS  #23 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.ReactHandle import react  #24 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.ReactHandle import reactInit  #24 (line in Coconut source)
from prelude.ListT import toList  #25 (line in Coconut source)
from prelude.System.Random import mkStdGen  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _outputs(msf: T.Any, xs: T.Any) -> T.Any:  #29 (line in Coconut source)
    return _coconut_tail_call_of(list)(runIdentity(embed(msf, xs)))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outputs)  #29 (line in Coconut source)


@MSF.proc  #32 (line in Coconut source)
@_coconut_lazy_annotated  #33 (line in Coconut source)
async def _average(x: float) -> float:  #33 (line in Coconut source)
    total = await M.sumS(x)  #34 (line in Coconut source)
    n = await M.count(())  #35 (line in Coconut source)
    return total / n  #36 (line in Coconut source)


# MSFs:



def test_memory() -> None:  #42 (line in Coconut source)
    assert _outputs(_average, [1, 2, 6]) == [1, 1.5, 3]  #43 (line in Coconut source)
    assert _outputs((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), [1, 2]) == [2, 4]  #44 (line in Coconut source)
    assert _outputs(M.iPre(0), [1, 2, 3]) == [0, 1, 2]  #45 (line in Coconut source)
    assert _outputs(M.next(0, M.count), "abc") == [0, 1, 2]  #46 (line in Coconut source)
    assert _outputs(M.iPost(9, M.count), "abc") == [9, 2, 3]  #47 (line in Coconut source)
    assert _outputs(M.fifo, [[1, 2, 3], [], [4,], [], []]) == [  #48 (line in Coconut source)
        Just(1), Just(2), Just(3), Just(4), nothing]  #49 (line in Coconut source)
    assert _outputs(M.mappendS, ["a", "b", "c"]) == ["a", "ba", "cba"]  #51 (line in Coconut source)
    assert _outputs(M.sumFrom(10), [1, 2]) == [11, 13]  #52 (line in Coconut source)
    assert _outputs(M.repeatedly((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), 1), [(),] * 4) == [2, 4, 8, 16]  #53 (line in Coconut source)
    assert _outputs(M.unfold(lambda n: (str(n), n + 1), 5), [(),] * 2) == ["5", "6"]  #54 (line in Coconut source)
    assert _outputs(M.mealy(lambda x, s: (x * s, x), 1), [2, 3, 4]) == [2, 6, 12]  #55 (line in Coconut source)
    assert _outputs(M.mapMaybeS(M.count), [Just("a"), nothing, Just("b")]) == [  #56 (line in Coconut source)
        Just(1), nothing, Just(2)]  #57 (line in Coconut source)
    streams = concatS(M.unfold(lambda n: ([n,] * n, n + 1), 0))  #59 (line in Coconut source)
    assert _outputs(streams, [(),] * 5) == [1, 2, 2, 3, 3]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memory)  #42 (line in Coconut source)


def test_running_again() -> None:  #63 (line in Coconut source)
    """Nothing is changed in place."""  #64 (line in Coconut source)
    after = runIdentity(_average.unMSF(4))[1]  #65 (line in Coconut source)
    assert _outputs(after, [8,]) == _outputs(after, [8,]) == [6,]  #66 (line in Coconut source)
    assert _outputs(_average, [1,]) == [1,]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_running_again)  #63 (line in Coconut source)


def test_arrows() -> None:  #70 (line in Coconut source)
    assert _outputs((_coconut_op_U26_U26_U26)(M.count, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [5, 6]) == [(1, 6), (2, 7)]  #71 (line in Coconut source)
    assert _outputs((_coconut_op_U2a_U2a_U2a)(M.sumS, M.count), [(5, 0), (6, 0)]) == [(5, 1), (11, 2)]  #72 (line in Coconut source)
    assert _outputs(second(M.sumS), [("a", 1), ("b", 2)]) == [("a", 1), ("b", 3)]  #73 (line in Coconut source)
    assert _outputs(left(M.sumS), [Left(1), Right("x"), Left(2)]) == [  #74 (line in Coconut source)
        Left(1), Right("x"), Left(3)]  #75 (line in Coconut source)
    assert _outputs((_coconut_op_U7c_U7c_U7c)(M.sumS, M.count), [Left(5), Right("x"), Left(2)]) == [5, 1, 7]  #77 (line in Coconut source)
    assert _outputs((andThen)(M.sumS, M.sumS), [1, 1, 1]) == [1, 3, 6]  #78 (line in Coconut source)
    assert _outputs(elementwise(str, M.count), "ab") == ["1", "2"]  #79 (line in Coconut source)
    assert _outputs(elementwise2((_coconut.operator.add), M.count, M.sumS), [5, 5]) == [6, 12]  #80 (line in Coconut source)
    assert _outputs(M.asMSF(constantly(3)), "ab") == [3, 3]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrows)  #70 (line in Coconut source)


def test_loop() -> None:  #84 (line in Coconut source)
    def body(pair: T.Any) -> T.Any:  #85 (line in Coconut source)
        return (pair[0] + 1, pair[0] * 2)  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"T": lambda: T})  #85 (line in Coconut source)


    assert _outputs(loop(M.asMSF(body)), [1, 2]) == [2, 3]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_loop)  #84 (line in Coconut source)


def test_numbers() -> None:  #89 (line in Coconut source)
    n = T.cast(T.Any, M.count)  #90 (line in Coconut source)
    assert _outputs(n * 2 + 1, "abc") == [3, 5, 7]  #91 (line in Coconut source)
    assert _outputs(1 - n, "ab") == [0, -1]  #92 (line in Coconut source)
    assert _outputs(abs(-n) / 2, "ab") == [0.5, 1]  #93 (line in Coconut source)
    assert _outputs(2**n, "abc") == [2, 4, 8]  #94 (line in Coconut source)
    assert _outputs(sin(n - n), "ab") == [0, 0]  #95 (line in Coconut source)
    assert _outputs(exp(0 * n), "ab") == [1, 1]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #89 (line in Coconut source)


def test_proc() -> None:  #99 (line in Coconut source)
    @MSF.proc  #100 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #101 (line in Coconut source)
    async def evens(x: int) -> T.Any:  #101 (line in Coconut source)
        """Only counts the even ones, and has an MSF in a loop."""  #102 (line in Coconut source)
        n = (await M.count(())) if x % 2 == 0 else None  #103 (line in Coconut source)
        sums = [await M.sumS(x + i) for i in range(2)]  #104 (line in Coconut source)
        return (n, sums)  #105 (line in Coconut source)


    assert _outputs(evens, [2, 3, 4]) == [  #107 (line in Coconut source)
        (1, [2, 3]), (None, [5, 7]), (2, [9, 12])]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_proc)  #99 (line in Coconut source)


def test_effects(capsys: T.Any) -> None:  #112 (line in Coconut source)
    @do  #113 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #114 (line in Coconut source)
    async def go() -> IO[T.Any]:  #114 (line in Coconut source)
        ref = await newIORef([])  #115 (line in Coconut source)
        note = lambda x: modifyIORef(ref, lambda xs: [*xs, x])  #116 (line in Coconut source)
        await embed((andThen)((andThen)(M.withSideEffect(note), M.sumS), arrM(note)), [1, 2])  #117 (line in Coconut source)
        await embed(M.withSideEffect_(note("!")), [1,])  #118 (line in Coconut source)
        return readIORef(ref)  #119 (line in Coconut source)


    assert unIO(go()) == [1, 1, 2, 3, "!"]  #121 (line in Coconut source)
    unIO(embed((andThen)(M.trace("x = "), M.traceWhen((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), putStrLn_, "big: ")), [1, 2]))  #122 (line in Coconut source)
    assert capsys.readouterr().out == "x = 1\nx = 2\nbig: 2\n"  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects)  #112 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def putStrLn_(s: str) -> IO[Unit]:  #126 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: print(s) or ())  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn_)  #126 (line in Coconut source)


def test_react_handles() -> None:  #129 (line in Coconut source)
    @do  #130 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #131 (line in Coconut source)
    async def go() -> IO[_coconut.typing.Sequence[int]]:  #131 (line in Coconut source)
        ref: IORef[T.Any] = await newIORef([])  #132 (line in Coconut source)
        handle = await reactInit(  #133 (line in Coconut source)
            (andThen)(M.count, arrM(lambda n: modifyIORef(ref, lambda xs: [*xs, n]))))  #134 (line in Coconut source)
        await react(handle)  #136 (line in Coconut source)
        await react(handle)  #137 (line in Coconut source)
        return readIORef(ref)  #138 (line in Coconut source)


    assert unIO(go()) == [1, 2]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_react_handles)  #129 (line in Coconut source)


def test_nondeterminism() -> None:  #143 (line in Coconut source)
    """In a proc, a monad can go on from the same place more than once."""  #144 (line in Coconut source)

    @MSF.proc  #146 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #147 (line in Coconut source)
    async def pairs(x: int) -> T.Any:  #147 (line in Coconut source)
        def _coconut_lambda_0(n: int):  #148 (line in Coconut source)
            return [n, n + 1]  #148 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #148 (line in Coconut source)



        a = await arrM((_coconut_lambda_0))(x)  #148 (line in Coconut source)
        b = await M.sumS(a)  #149 (line in Coconut source)
        return (a, b)  #150 (line in Coconut source)


    assert embed(pairs, [1, 5]) == [  #152 (line in Coconut source)
        [(1, 1), (5, 6)], [(1, 1), (6, 7)], [(2, 2), (5, 7)], [(2, 2), (6, 8)]]  #153 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #155 (line in Coconut source)
        return [x * 10,]  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #155 (line in Coconut source)



    assert embed((alt)(arrM(lambda x: [x,]), arrM((_coconut_lambda_1))), [1,]) == [[1,], [10,]]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nondeterminism)  #143 (line in Coconut source)


def test_long_runs() -> None:  #161 (line in Coconut source)
    n = 20000  #162 (line in Coconut source)
    assert _outputs(M.count, range(n))[-1] == n  #163 (line in Coconut source)
    unIO(reactimateB((andThen)(M.count, (_coconut_complex_partial(_coconut.operator.ge, {1: n}, 2, ())))))  #164 (line in Coconut source)


# The transformers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_runs)  #161 (line in Coconut source)


def test_reader_writer_state() -> None:  #170 (line in Coconut source)
    scaled = (andThen)(M.sumS, arrM(lambda x: ReaderT(lambda k: pure(k * x))))  #171 (line in Coconut source)
    assert _outputs(runReaderS_(scaled, 10), [1, 2]) == [10, 30]  #172 (line in Coconut source)
    assert _outputs(runReaderS(scaled), [(1, 1), (2, 2)]) == [1, 6]  #173 (line in Coconut source)
    assert _outputs(runReaderS(readerS(M.asMSF(ident))), [(1, "a"),]) == [(1, "a"),]  #174 (line in Coconut source)

    @_coconut_tco  #176 (line in Coconut source)
    def _coconut_lambda_2(x: int):  #176 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(pure((x + 1, [x,])))  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #176 (line in Coconut source)



    logged = arrM((_coconut_lambda_2))  #176 (line in Coconut source)
    assert _outputs(runWriterS((andThen)(logged, logged)), [1, 5]) == [  #177 (line in Coconut source)
        ([1, 2], 3),  #178 (line in Coconut source)
        ([5, 6], 7)]  #179 (line in Coconut source)
    def _coconut_lambda_3(x: int):  #181 (line in Coconut source)
        return ([x,], -x)  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"int": lambda: int})  #181 (line in Coconut source)



    assert _outputs(runWriterS(writerS(M.asMSF((_coconut_lambda_3)))), [1,]) == [([1,], -1),]  #181 (line in Coconut source)

    ticking = arrM(lambda x: StateT(lambda s: pure((x * s, s + 1))))  #185 (line in Coconut source)
    assert _outputs(runStateS_(ticking, 1), [5, 5, 5]) == [(2, 5), (3, 10), (4, 15)]  #186 (line in Coconut source)
    assert _outputs(runStateS__(ticking, 1), [5, 5, 5]) == [5, 10, 15]  #187 (line in Coconut source)
    assert _outputs(runStateS(ticking), [(3, 2),]) == [(4, 6),]  #188 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((s + x, s)) for [s, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #189 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #189 (line in Coconut source)
                s = _coconut.unmatched  #189 (line in Coconut source)
                x = _coconut.unmatched  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, x))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #189 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, x))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_0[0]  #189 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #189 (line in Coconut source)
            if _coconut_match_kwargs:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, x))', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            s = _coconut_match_set_name_s  #189 (line in Coconut source)
            x = _coconut_match_set_name_x  #189 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #189 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((s, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
            return (s + x, s)  #189 (line in Coconut source)

    assert _outputs(runStateS__(stateS(M.asMSF(((lambda _coconut_lambda_arg_0: ([((s + x, s)) for [s, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))), 0), [1, 2, 3]) == [  #189 (line in Coconut source)
        0, 1, 3]  #190 (line in Coconut source)

    both = arrM(lambda x: RWST(lambda r, s: pure((r + x, s + 1, [s,]))))  #193 (line in Coconut source)
    assert _outputs(runRWSS(both), [(1, 2, 3),]) == [([2,], 3, 4),]  #194 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(([x,], s * 2, r)) for [r, s, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #195 (line in Coconut source)
    else:  #195 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #195 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #195 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #195 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #195 (line in Coconut source)
                r = _coconut.unmatched  #195 (line in Coconut source)
                s = _coconut.unmatched  #195 (line in Coconut source)
                x = _coconut.unmatched  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s, x))', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #195 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s, x))', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_1[0]  #195 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_1[1]  #195 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[2]  #195 (line in Coconut source)
            if _coconut_match_kwargs:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s, x))', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            r = _coconut_match_set_name_r  #195 (line in Coconut source)
            s = _coconut_match_set_name_s  #195 (line in Coconut source)
            x = _coconut_match_set_name_x  #195 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #195 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, s, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
            return ([x,], s * 2, r)  #195 (line in Coconut source)

    again = rwsS(M.asMSF(((lambda _coconut_lambda_arg_0: ([(([x,], s * 2, r)) for [r, s, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #195 (line in Coconut source)
    assert _outputs(runRWSS(again), [(1, 2, 3),]) == [([3,], 4, 1),]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reader_writer_state)  #170 (line in Coconut source)


def test_random() -> None:  #199 (line in Coconut source)
    dice = evalRandS(getRandomRS((1, 6)), mkStdGen(1))  #200 (line in Coconut source)
    rolls = _outputs(dice, [(),] * 50)  #201 (line in Coconut source)
    assert set(rolls) == {1, 2, 3, 4, 5, 6} and rolls == _outputs(dice, [(),] * 50)  #202 (line in Coconut source)
    given = evalRandS(getRandomRS_, mkStdGen(1))  #203 (line in Coconut source)
    assert _outputs(given, [(1, 1), (5, 5)]) == [1, 5]  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random)  #199 (line in Coconut source)


def test_lists() -> None:  #207 (line in Coconut source)
    both = sequenceS([M.sumS, M.count])  #208 (line in Coconut source)
    assert _outputs(widthFirst(both), [5, 5]) == [[5, 1], [10, 2]]  #209 (line in Coconut source)
    ends = runIdentity(toList(embed(both, [5, 5])))  #210 (line in Coconut source)
    assert [list(x) for x in ends] == [[5, 10], [1, 2]]  #211 (line in Coconut source)
    assert _outputs(mapMSF(M.sumS), [[1, 2], [], [3,]]) == [[1, 3], [], [6,]]  #212 (line in Coconut source)


# Ending:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #207 (line in Coconut source)


def test_except() -> None:  #218 (line in Coconut source)
    until_big = (andThen)(throwOnCond((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), "big"), M.sumS)  #219 (line in Coconut source)
    assert runIdentity(runExceptT(embed(until_big, [1, 2, 3]))) == Left("big")  #220 (line in Coconut source)
    assert runIdentity(runExceptT(embed(until_big, [1, 2]))) == Right([1, 3])  #221 (line in Coconut source)
    assert _outputs(catchS(until_big, lambda e: M.constM(pure(e))), [1, 2, 3, 1]) == [  #222 (line in Coconut source)
        1, 3, "big", "big"]  #223 (line in Coconut source)
    assert _outputs(exceptS(until_big), [1, 3, 1]) == [Right(1), Left("big"), Right(2)]  #225 (line in Coconut source)
    assert _outputs(  #226 (line in Coconut source)
        catchS(tagged(until_big), lambda e: M.asMSF(const(e))), [(1, "a"), (3, "b"), (1, "c")]  #227 (line in Coconut source)
        ) == [1, "b", "b"]  #228 (line in Coconut source)
    ending = untilE(M.count, M.asMSF(lambda n: Just(n) if n == 3 else nothing))  #229 (line in Coconut source)
    assert _outputs(exceptS(ending), "abc") == [Right(1), Right(2), Left(3)]  #230 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    def _coconut_lambda_6(x: int):  #231 (line in Coconut source)
        return _coconut_tail_call_of(Identity)(x > 1)  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"int": lambda: int})  #231 (line in Coconut source)



    assert _outputs(exceptS(throwOnCondM((_coconut_lambda_6), "x")), [1, 2]) == [  #231 (line in Coconut source)
        Right(1), Left("x")]  #232 (line in Coconut source)
    assert _outputs(exceptS(throwOn("t")), [False, True]) == [Right(()), Left("t")]  #234 (line in Coconut source)
    assert _outputs(exceptS(throwOn_), [(False, 1), (True, 2)]) == [Right(()), Left(2)]  #235 (line in Coconut source)
    assert _outputs(exceptS(pass_), [1,]) == [Right(1),]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_except)  #218 (line in Coconut source)


def test_msf_except() -> None:  #239 (line in Coconut source)
    @do  #240 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"MSFExcept": lambda: not TYPE_CHECKING and MSFExcept, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #241 (line in Coconut source)
    async def phases() -> MSFExcept[T.Any, int, T.Any, T.Any]:  #241 (line in Coconut source)
        last_one = await try_((andThen)(M.count, throwOnCond((_coconut_complex_partial(_coconut.operator.eq, {1: 3}, 2, ())), "three")))  #242 (line in Coconut source)
        x = await currentInput  #243 (line in Coconut source)
        await listToMSFExcept(["p", "q"])  #244 (line in Coconut source)
        @_coconut_tco  #245 (line in Coconut source)
        def _coconut_lambda_7(z: int):  #245 (line in Coconut source)
            return _coconut_tail_call_of(pure)((("step", z), z * 2))  #245 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"int": lambda: int})  #245 (line in Coconut source)



        y = await step((_coconut_lambda_7))  #245 (line in Coconut source)
        @_coconut_tco  #246 (line in Coconut source)
        def _coconut_lambda_8(z: int):  #246 (line in Coconut source)
            return _coconut_tail_call_of(pure)(z + 1)  #246 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"int": lambda: int})  #246 (line in Coconut source)



        once_y = await once((_coconut_lambda_8))  #246 (line in Coconut source)
        return safe(constM(pure((last_one, x, y, once_y))))  #247 (line in Coconut source)


    assert _outputs(safely(phases()), range(1, 9)) == [  #249 (line in Coconut source)
        1, 2, "p", "q", ("step", 5), *[("three", 3, 10, 7),] * 3]  #250 (line in Coconut source)
    assert _outputs(  #252 (line in Coconut source)
        performOnFirstSample(pure(M.sumS)), [1, 2]  #253 (line in Coconut source)
        ) == [1, 3]  #254 (line in Coconut source)
    assert unIO(reactimateExcept(try_((andThen)(M.count, arrM(  #255 (line in Coconut source)
        lambda n: throwE(n) if n == 5 else pure(()))  #256 (line in Coconut source)
        )))) == 5  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_msf_except)  #239 (line in Coconut source)


def test_switches() -> None:  #260 (line in Coconut source)
    at_two = (andThen)(M.count, (lambda n: (n, Just(n * 100) if n == 2 else nothing)))  #261 (line in Coconut source)
    after = lambda x: M.count.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #262 (line in Coconut source)
    assert _outputs(switch(at_two, after), "abcd") == [1, 201, 202, 203]  #263 (line in Coconut source)
    assert _outputs(dSwitch(at_two, after), "abcd") == [1, 2, 201, 202]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_switches)  #260 (line in Coconut source)


def test_maybe() -> None:  #267 (line in Coconut source)
    assert _outputs(runMaybeS(listToMaybeS([1, 2])), "abc") == [  #268 (line in Coconut source)
        Just(1),  #269 (line in Coconut source)
        Just(2),  #270 (line in Coconut source)
        nothing]  #271 (line in Coconut source)
    assert _outputs(runMaybeS(exitWhen((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())))), [1, 2]) == [Just(1), nothing]  #273 (line in Coconut source)
    assert _outputs(runMaybeS(exit), [1,]) == [nothing,]  #274 (line in Coconut source)
    assert _outputs(runMaybeS(maybeExit), [Just(1), nothing]) == [Just(1), nothing]  #275 (line in Coconut source)
    assert _outputs(  #276 (line in Coconut source)
        catchMaybe(untilMaybe(M.count, M.asMSF((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())))), M.asMSF(ident)), "abcd"  #277 (line in Coconut source)
        ) == [1, 2, "c", "d"]  #278 (line in Coconut source)
    assert _outputs(runMaybeS(exceptToMaybeS(throwS)), [1,]) == [nothing,]  #279 (line in Coconut source)

    @do  #281 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #282 (line in Coconut source)
    async def go() -> IO[T.Any]:  #282 (line in Coconut source)
        ref: IORef[T.Any] = await newIORef([])  #283 (line in Coconut source)
        await embed_(arrM(lambda x: modifyIORef(ref, lambda xs: [*xs, x])), [1, 2, 3])  #284 (line in Coconut source)
        await reactimateMaybe(exit)  #285 (line in Coconut source)
        return readIORef(ref)  #286 (line in Coconut source)


    assert unIO(go()) == [1, 2, 3]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maybe)  #267 (line in Coconut source)


def test_other_monads() -> None:  #291 (line in Coconut source)
    lifted = (andThen)(M.liftTransS(M.sumS), arrM(lambda x: ReaderT(lambda k: pure(k + x))))  #292 (line in Coconut source)
    assert _outputs(runReaderS_(lifted, 1), [1, 2]) == [2, 4]  #293 (line in Coconut source)
    from_io = (_coconut_op_U5e_U3e_U3e_U3e)(arrM(lambda x: IO(lambda: x + 1)), arrM(lambda x: ReaderT(lambda k: pure(k * x))))  #294 (line in Coconut source)
    assert unIO(embed(runReaderS_(from_io, 10), [1, 2])) == [20, 30]  #295 (line in Coconut source)
    assert unIO(embed(runReaderS_(M.liftBaseM(lambda x: IO(lambda: x * 3)), 10), [1,])) == [3,]  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_monads)  #291 (line in Coconut source)
