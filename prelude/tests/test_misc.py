#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5dc02c4a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_misc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Debug.Trace, Data.Fixed, ST, Control.Concurrent, and ReadP."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import bind  #6 (line in Coconut source)
from prelude.base.classes import seqM  #6 (line in Coconut source)
from prelude.base.foldable import mapM_  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.read import reads  #10 (line in Coconut source)
from prelude.Control.Monad import replicateM  #11 (line in Coconut source)
from prelude.Debug.Trace import trace  #12 (line in Coconut source)
from prelude.Debug.Trace import traceShowId  #12 (line in Coconut source)
from prelude.Debug.Trace import traceShow  #12 (line in Coconut source)
from prelude.Data.Fixed import mod_  #13 (line in Coconut source)
from prelude.Data.Fixed import div_  #13 (line in Coconut source)
from prelude.Data.Fixed import divMod_  #13 (line in Coconut source)
from prelude.Data.Fixed import showFixed  #13 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #14 (line in Coconut source)
from prelude.Data.STRef import newSTRef  #15 (line in Coconut source)
from prelude.Data.STRef import modifySTRef  #15 (line in Coconut source)
from prelude.Data.STRef import readSTRef  #15 (line in Coconut source)
from prelude.Data.STRef import writeSTRef  #15 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #16 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #16 (line in Coconut source)
from prelude.Control.Concurrent import newEmptyMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent import newMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent import putMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent import takeMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent import readMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent import tryTakeMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent import tryPutMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent import modifyMVar_  #16 (line in Coconut source)
from prelude.Control.Concurrent import newChan  #16 (line in Coconut source)
from prelude.Control.Concurrent import writeChan  #16 (line in Coconut source)
from prelude.Control.Concurrent import readChan  #16 (line in Coconut source)
from prelude.Control.Concurrent import writeList2Chan  #16 (line in Coconut source)
import prelude.Text.ParserCombinators.ReadP as P  #32 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import _coconut_op_U2b_U2b_U2b  #33 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import _coconut_op_U3c_U2b_U2b  #33 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #34 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #34 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #34 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #34 (line in Coconut source)


def test_trace(capsys: T.Any) -> None:  #37 (line in Coconut source)
    assert trace("hello", 5) == 5  #38 (line in Coconut source)
    assert traceShowId([1, 2]) == [1, 2]  #39 (line in Coconut source)
    assert traceShow(Just(1), "x") == "x"  #40 (line in Coconut source)
    assert capsys.readouterr().err == "hello\n[1,2]\nJust 1\n"  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trace)  #37 (line in Coconut source)


def test_fixed() -> None:  #44 (line in Coconut source)
    assert mod_(5.5, 2) == 1.5  #45 (line in Coconut source)
    assert div_(5.5, 2) == 2  #46 (line in Coconut source)
    assert mod_(-7, 2) == 1  #47 (line in Coconut source)
    assert divMod_(7.5, -2) == (-4, -0.5)  #48 (line in Coconut source)
    assert showFixed(False, 3.25, 100) == "3.25"  #49 (line in Coconut source)
    assert showFixed(True, 3.25) == "3.25"  #50 (line in Coconut source)
    assert showFixed(False, 3.25, 1000) == "3.250"  #51 (line in Coconut source)
    assert showFixed(False, -1.5, 10) == "-1.5"  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fixed)  #44 (line in Coconut source)


def test_st() -> None:  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def sumST(xs: _coconut.typing.Iterable[int]) -> int:  #56 (line in Coconut source)
        return _coconut_tail_call_of(runST)(  #57 (line in Coconut source)
            (bind)  #59 (line in Coconut source)
            (  #57 (line in Coconut source)
            newSTRef(0),  #58 (line in Coconut source)
                (lambda ref: (seqM)(mapM_(lambda x: modifySTRef(ref, _coconut_partial((_coconut.operator.add), x)), xs), readSTRef(ref)))))  #60 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumST, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #56 (line in Coconut source)


    assert sumST(range(101)) == 5050  #64 (line in Coconut source)
    assert runST((bind)(newSTRef(1), (lambda r: (seqM)(writeSTRef(r, 7), readSTRef(r))))) == 7  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_st)  #55 (line in Coconut source)


def test_mvar() -> None:  #68 (line in Coconut source)
    handoff = (bind)(newEmptyMVar,  #69 (line in Coconut source)
        (lambda mv: (seqM)(forkIO(putMVar(mv, "from thread")), takeMVar(mv))))  #70 (line in Coconut source)
    assert unIO(handoff) == "from thread"  #72 (line in Coconut source)
    assert unIO((bind)(newEmptyMVar, tryTakeMVar)) == nothing  #73 (line in Coconut source)
    assert unIO((bind)(newMVar(1), (lambda mv: tryPutMVar(mv, 2)))) is False  #74 (line in Coconut source)
    assert unIO((bind)(newMVar(1), (lambda mv: tryTakeMVar(mv)))) == Just(1)  #75 (line in Coconut source)
    counter = (bind)(newMVar(0), (lambda mv: (bind)(  #76 (line in Coconut source)
        replicateM(10, forkIO(modifyMVar_(mv, lambda x: pure(x + 1))))  #77 (line in Coconut source)
        , (lambda tids: (seqM)(mapM_(waitThread, tids), readMVar(mv))))))  #78 (line in Coconut source)
    assert unIO(counter) == 10  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvar)  #68 (line in Coconut source)


def test_chan() -> None:  #82 (line in Coconut source)
    prog = (bind)(newChan,  #83 (line in Coconut source)
        (lambda ch: (seqM)(forkIO(mapM_(_coconut_partial(writeChan, ch), range(5))), replicateM(5, readChan(ch)))))  #84 (line in Coconut source)
    assert unIO(prog) == [0, 1, 2, 3, 4]  #86 (line in Coconut source)
    chan = unIO(newChan)  #87 (line in Coconut source)
    assert unIO(writeList2Chan(chan, [])) == () == unIO(writeList2Chan(chan, [1, 2]))  #88 (line in Coconut source)
    assert unIO(replicateM(2, readChan(chan))) == [1, 2]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chan)  #82 (line in Coconut source)


number = ((_coconut_op_U3c_U24_U3e)(int, P.munch1(str.isdigit)))  #92 (line in Coconut source)


def test_readp_basics() -> None:  #95 (line in Coconut source)
    assert P.readP_to_S((_coconut_op_U3c_U2a)(P.sepBy(number, P.char(",")), P.eof), "1,22,333") == [  #96 (line in Coconut source)
        ([1, 22, 333], ""),]  #97 (line in Coconut source)
    assert P.readP_to_S(P.many(P.char("a")), "aa") == [  #99 (line in Coconut source)
        ([], "aa"), (["a",], "a"), (["a", "a"], "")]  #100 (line in Coconut source)
    assert P.readP_to_S((_coconut_op_U2b_U2b_U2b)(P.string("ab"), P.string("a")), "abc") == [  #102 (line in Coconut source)
        ("a", "bc"), ("ab", "c")]  #103 (line in Coconut source)
    assert P.readP_to_S((_coconut_op_U3c_U2b_U2b)(P.string("ab"), P.string("a")), "abc") == [("ab", "c"),]  #105 (line in Coconut source)
    assert P.readP_to_S(P.gather(P.count(2, P.get)), "abc") == [  #106 (line in Coconut source)
        (("ab", ["a", "b"]), "c"),]  #107 (line in Coconut source)
    assert P.readP_to_S(P.manyTill(P.get, P.string("--")), "ab--c") == [  #109 (line in Coconut source)
        (["a", "b"], "c"),]  #110 (line in Coconut source)
    assert P.readP_to_S(P.option(0, number), "x") == [(0, "x"),]  #112 (line in Coconut source)
    assert P.readP_to_S((_coconut_op_U3c_U2a)(P.endBy(number, P.char(";")), P.eof), "1;2;") == [([1, 2], ""),]  #113 (line in Coconut source)
    assert P.readP_to_S((_coconut_op_U3c_U2a)(P.readS_to_P(reads), P.eof), "Just 3") == [(Just(3), ""),]  #114 (line in Coconut source)
    assert P.readP_to_S(P.look, "abc") == [("abc", "abc"),]  #115 (line in Coconut source)
    assert P.readP_to_S((_coconut_op_U3c_U7c_U3e)(P.pfail, P.char("a")), "a") == [("a", ""),]  #116 (line in Coconut source)
    assert len(P.readP_to_S((_coconut_op_U3c_U2a)(P.many(P.char("a")), P.eof), "a" * 5000)) == 1  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_readp_basics)  #95 (line in Coconut source)


def test_readp_expressions() -> None:  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def tok(p: P.ReadP) -> P.ReadP:  #121 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U2a))(p, P.skipSpaces)  #121 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tok, None, lambda: {"P": lambda: P})  #121 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def sym(c: str) -> P.ReadP:  #122 (line in Coconut source)
        return _coconut_tail_call_of(tok)(P.char(c))  #122 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sym, None, lambda: {"str": lambda: str, "P": lambda: P})  #122 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def atom() -> P.ReadP:  #124 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(tok(number), P.between(  #124 (line in Coconut source)
            sym("("), sym(")"), P.ReadP(lambda s, i: expr().run(s, i))))  #125 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(atom, None, lambda: {"P": lambda: P})  #124 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def term() -> P.ReadP:  #128 (line in Coconut source)
        return _coconut_tail_call_of(P.chainl1)(  #128 (line in Coconut source)
            atom(), (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(sym("*"), pure((_coconut.operator.mul)))), ((_coconut_op_U2a_U3e)(sym("/"), pure((_coconut.operator.floordiv))))))  #129 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(term, None, lambda: {"P": lambda: P})  #128 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def expr() -> P.ReadP:  #132 (line in Coconut source)
        return _coconut_tail_call_of(P.chainl1)(  #132 (line in Coconut source)
            term(), (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(sym("+"), pure((_coconut.operator.add)))), ((_coconut_op_U2a_U3e)(sym("-"), pure((_coconut_minus))))))  #133 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(expr, None, lambda: {"P": lambda: P})  #132 (line in Coconut source)


    assert (  #136 (line in Coconut source)
        P.readP_to_Maybe((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(P.skipSpaces, expr()), P.eof), " 1 + 2 * (3 - 1) - 10 / 5 ")  #137 (line in Coconut source)
        == Just(3))  #138 (line in Coconut source)
    assert P.readP_to_Maybe((_coconut_op_U3c_U2a)(expr(), P.eof), "1 +") == nothing  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        P.readP_to_S((_coconut_op_U3c_U2a)(P.chainr1(number, (_coconut_op_U2a_U3e)(P.char("^"), pure((_coconut.operator.pow)))), P.eof), "2^3^2")  #142 (line in Coconut source)
        == [(512, ""),])  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_readp_expressions)  #120 (line in Coconut source)


def test_readp_do() -> None:  #147 (line in Coconut source)
    @do  #148 (line in Coconut source)
    def pair() -> T.Any:  #149 (line in Coconut source)
        a = yield number  #150 (line in Coconut source)
        yield P.char(",")  #151 (line in Coconut source)
        b = yield number  #152 (line in Coconut source)
        return (a, b)  #153 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair, None, lambda: {"T": lambda: T})  #148 (line in Coconut source)


    assert P.readP_to_S((_coconut_op_U3c_U2a)(pair(), P.eof), "4,5") == [((4, 5), ""),]  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_readp_do)  #147 (line in Coconut source)
