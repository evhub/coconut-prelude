#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2dc79bce

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_megaparsec_transformers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Megaparsec's parsers and combinators in monad transformers over Parsec, as with Haskell's MonadParsec."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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

from prelude import Just  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude.Data.Either import isLeft  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #9 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #9 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #9 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #9 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #9 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #10 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #10 (line in Coconut source)
from prelude.Control.Monad.State import get  #10 (line in Coconut source)
from prelude.Control.Monad.State import modify  #10 (line in Coconut source)
from prelude.Control.Monad.State import put  #10 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #10 (line in Coconut source)
from prelude.Control.Monad.Writer import WriterT  #11 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriterT  #11 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #11 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #12 (line in Coconut source)
from prelude.Text.Megaparsec import asParsec  #12 (line in Coconut source)
from prelude.Text.Megaparsec import between  #12 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #12 (line in Coconut source)
from prelude.Text.Megaparsec import count_  #12 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #12 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #12 (line in Coconut source)
from prelude.Text.Megaparsec import hidden  #12 (line in Coconut source)
from prelude.Text.Megaparsec import label  #12 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #12 (line in Coconut source)
from prelude.Text.Megaparsec import lookAhead  #12 (line in Coconut source)
from prelude.Text.Megaparsec import many  #12 (line in Coconut source)
from prelude.Text.Megaparsec import manyTill  #12 (line in Coconut source)
from prelude.Text.Megaparsec import match_  #12 (line in Coconut source)
from prelude.Text.Megaparsec import notFollowedBy  #12 (line in Coconut source)
from prelude.Text.Megaparsec import observing  #12 (line in Coconut source)
from prelude.Text.Megaparsec import option  #12 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #12 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #12 (line in Coconut source)
from prelude.Text.Megaparsec import region  #12 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy  #12 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #12 (line in Coconut source)
from prelude.Text.Megaparsec import skipMany  #12 (line in Coconut source)
from prelude.Text.Megaparsec import some  #12 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #12 (line in Coconut source)
from prelude.Text.Megaparsec import withRecovery  #12 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #40 (line in Coconut source)
from prelude.Text.Megaparsec.Char import space1  #40 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #40 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as L  #41 (line in Coconut source)

from prelude.tests.helpers import raised  #43 (line in Coconut source)


@do  #46 (line in Coconut source)
@_coconut_lazy_annotated  #47 (line in Coconut source)
async def number() -> StateT[int, Parsec, int]:  #47 (line in Coconut source)
    """A number, which it adds to the state."""  #48 (line in Coconut source)
    n = await L.decimal  #49 (line in Coconut source)
    await modify((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())))  #50 (line in Coconut source)
    return pure(n)  #51 (line in Coconut source)



@_coconut_tco  #54 (line in Coconut source)
def run_state(  #54 (line in Coconut source)
    p: T.Any,  #55 (line in Coconut source)
    inp: str,  #56 (line in Coconut source)
    start: T.Any=0  #57 (line in Coconut source)
    ) -> T.Any:  #58 (line in Coconut source)
    return _coconut_tail_call_of(parse)(runStateT(p, start), "", inp)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_state)  #54 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def error(result: T.Any) -> str:  #61 (line in Coconut source)
    return _coconut_tail_call_of(errorBundlePretty)(result.x)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #61 (line in Coconut source)


def test_parsers_lift_themselves():  #64 (line in Coconut source)
    assert run_state(number(), "12") == Right((12, 12))  #65 (line in Coconut source)
    assert run_state((_coconut_op_U2a_U3e)(char("+"), number()), "+12") == Right((12, 12))  #66 (line in Coconut source)
    assert run_state((_coconut_op_U3c_U2a)(number(), eof), "12") == Right((12, 12))  #67 (line in Coconut source)
    assert run_state((_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), number()), "12") == Right((24, 12))  #68 (line in Coconut source)
    assert isLeft(run_state(number(), "x"))  #69 (line in Coconut source)



def test_combinators():  #72 (line in Coconut source)
    ps: T.Any = [  #73 (line in Coconut source)
        (sepBy(number(), char(",")), "1,2,3", ([1, 2, 3], 6)),  #74 (line in Coconut source)
        (sepBy(number(), char(",")), "", ([], 0)),  #75 (line in Coconut source)
        (sepBy1(number(), char(",")), "4", ([4,], 4)),  #76 (line in Coconut source)
        (many((_coconut_op_U3c_U2a)(number(), char(";"))), "1;2;", ([1, 2], 3)),  #77 (line in Coconut source)
        (some((_coconut_op_U3c_U2a)(number(), char(";"))), "1;2;", ([1, 2], 3)),  #78 (line in Coconut source)
        (between(char("("), char(")"), number()), "(5)", (5, 5)),  #79 (line in Coconut source)
        (optional(number()), "5", (Just(5), 5)),  #80 (line in Coconut source)
        (optional(number()), "", (nothing, 0)),  #81 (line in Coconut source)
        (option(9, number()), "", (9, 0)),  #82 (line in Coconut source)
        (choice([(_coconut_op_U2a_U3e)(char("x"), pure(0)), number()]), "7", (7, 7)),  #83 (line in Coconut source)
        (manyTill((_coconut_op_U3c_U2a)(number(), char(" ")), char(".")), "1 2 .", ([1, 2], 3)),  #84 (line in Coconut source)
        (count_(1, 2, (_coconut_op_U3c_U2a)(number(), char(" "))), "1 2 3 ", ([1, 2], 3)),  #85 (line in Coconut source)
        (skipMany((_coconut_op_U3c_U2a)(number(), char(" "))), "1 2 ", ((), 3)),  #86 (line in Coconut source)
        (match_(number()), "42", (("42", 42), 42))]  #87 (line in Coconut source)
    assert [run_state(p, inp) for p, inp, _ in ps] == [Right(out) for _, _, out in ps]  #89 (line in Coconut source)



def test_alternatives_restore_the_state():  #92 (line in Coconut source)
    pair: T.Any = (_coconut_op_U3c_U2a)(number(), char("!"))  #93 (line in Coconut source)
    assert run_state((_coconut_op_U3c_U7c_U3e)(try_(pair), number()), "5") == Right((5, 5))  #94 (line in Coconut source)
    assert run_state((_coconut_op_U3c_U7c_U3e)(try_(pair), number()), "5!") == Right((5, 5))  #95 (line in Coconut source)
    # without try_, it has consumed input
    assert isLeft(run_state((_coconut_op_U3c_U7c_U3e)(pair, number()), "5"))  #97 (line in Coconut source)
    # a parser on the left, and an action on the right
    assert run_state((_coconut_op_U3c_U7c_U3e)(char("a"), number()), "5") == Right((5, 5))  #99 (line in Coconut source)
    assert run_state((_coconut_op_U3c_U7c_U3e)(char("a"), number()), "a") == Right(("a", 0))  #100 (line in Coconut source)



def test_labels():  #103 (line in Coconut source)
    assert "expecting thing" in error(run_state(label("thing", number()), "x"))  #104 (line in Coconut source)
    assert "expecting" not in error(run_state(hidden(number()), "x"))  #105 (line in Coconut source)
    assert "expecting integer" in error(run_state(try_(number()), "x"))  #106 (line in Coconut source)



def test_lookAhead():  #109 (line in Coconut source)
    # the result is kept, but neither the state nor the position
    assert run_state(_pair(lookAhead(number()), number()), "5") == Right(((5, 5), 5))  #111 (line in Coconut source)
    assert run_state((_coconut_op_U2a_U3e)(notFollowedBy(number()), char("x")), "x") == Right(("x", 0))  #112 (line in Coconut source)
    assert isLeft(run_state(notFollowedBy(number()), "5"))  #113 (line in Coconut source)



@do  #116 (line in Coconut source)
@_coconut_lazy_annotated  #117 (line in Coconut source)
async def _pair(p: T.Any, q: T.Any) -> StateT[int, Parsec, T.Any]:  #117 (line in Coconut source)
    x = await p  #118 (line in Coconut source)
    y = await q  #119 (line in Coconut source)
    return pure((x, y))  #120 (line in Coconut source)



def test_observing_and_withRecovery():  #123 (line in Coconut source)
    good = run_state(observing(number()), "5")  #124 (line in Coconut source)
    assert good == Right((Right(5), 5))  #125 (line in Coconut source)
    failed: T.Any = run_state(observing((_coconut_op_U2a_U3e)(put(100), number())), "x", 1)  #126 (line in Coconut source)
    assert (isinstance)(failed.x[0], Left)  #127 (line in Coconut source)
    assert failed.x[1] == 1, TYPE_CHECKING or _coconut_assert_msg('failed.x[1] == 1', 'failed.x[1]', failed.x[1])  #128 (line in Coconut source)
    recovered = withRecovery(lambda _: (_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1000}, 2, ()))), pure(-1)), number())  #129 (line in Coconut source)
    assert run_state(recovered, "5") == Right((5, 5))  #130 (line in Coconut source)
    assert run_state(recovered, "x") == Right((-1, 1000))  #131 (line in Coconut source)
    assert isLeft(run_state(region(ident, number()), "x"))  #132 (line in Coconut source)
    assert run_state(region(ident, number()), "5") == Right((5, 5))  #133 (line in Coconut source)



def test_reader():  #136 (line in Coconut source)
    @do  #137 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ReaderT": lambda: not TYPE_CHECKING and ReaderT, "int": lambda: not TYPE_CHECKING and int, "Parsec": lambda: not TYPE_CHECKING and Parsec})  #138 (line in Coconut source)
    async def digits() -> ReaderT[int, Parsec, int]:  #138 (line in Coconut source)
        n = await L.decimal  #139 (line in Coconut source)
        factor = await ask  #140 (line in Coconut source)
        return pure(n * factor)  #141 (line in Coconut source)


    items = sepBy(digits(), char(","))  #143 (line in Coconut source)
    assert parse(runReaderT(items, 10), "", "1,2") == Right([10, 20])  #144 (line in Coconut source)
    assert parse(runReaderT(local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), items), 10), "", "1,2") == Right([11, 22])  #145 (line in Coconut source)
    assert parse(runReaderT((_coconut_op_U3c_U2a)(asks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), lookAhead(digits())), 1), "", "1") == Right(2)  #146 (line in Coconut source)



def test_writer():  #149 (line in Coconut source)
    @do  #150 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"WriterT": lambda: not TYPE_CHECKING and WriterT, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str, "Parsec": lambda: not TYPE_CHECKING and Parsec, "int": lambda: not TYPE_CHECKING and int})  #151 (line in Coconut source)
    async def logged() -> WriterT[T.List[str], Parsec, int]:  #151 (line in Coconut source)
        n = await L.decimal  #152 (line in Coconut source)
        await tell([f"saw {n}",])  #153 (line in Coconut source)
        return pure(n)  #154 (line in Coconut source)


    run: T.Any = lambda p: parse(runWriterT(p), "", "1,2")  #156 (line in Coconut source)
    assert run(sepBy(logged(), char(","))) == Right(([1, 2], ["saw 1", "saw 2"]))  #157 (line in Coconut source)
    # lookAhead forgets what was written
    assert run((_coconut_op_U2a_U3e)(lookAhead(logged()), logged())) == Right((1, ["saw 1",]))  #159 (line in Coconut source)



def test_nested_transformers():  #162 (line in Coconut source)
    @do  #163 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ReaderT": lambda: not TYPE_CHECKING and ReaderT, "int": lambda: not TYPE_CHECKING and int, "StateT": lambda: not TYPE_CHECKING and StateT, "Parsec": lambda: not TYPE_CHECKING and Parsec, "T": lambda: not TYPE_CHECKING and T})  #164 (line in Coconut source)
    async def item() -> ReaderT[int, StateT[int, Parsec, T.Any], int]:  #164 (line in Coconut source)
        n = await L.decimal  #165 (line in Coconut source)
        by = await ask  #166 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: n * by}, 2, ())))  #167 (line in Coconut source)
        return pure(n)  #168 (line in Coconut source)


    run: T.Any = lambda p, inp: parse(runStateT(runReaderT(p, 10), 0), "", inp)  #170 (line in Coconut source)
    assert run(sepBy(item(), char(",")), "1,2") == Right(([1, 2], 30))  #171 (line in Coconut source)
    assert run((_coconut_op_U2a_U3e)(lookAhead(item()), item()), "3") == Right((3, 30))  #172 (line in Coconut source)
    assert run((_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U3c_U2a)(item(), char("!"))), item()), "3") == Right((3, 30))  #173 (line in Coconut source)
    observed: T.Any = run(observing((_coconut_op_U3c_U2a)(item(), char("!"))), "3")  #174 (line in Coconut source)
    assert (isinstance)(observed.x[0], Left)  #175 (line in Coconut source)
    assert observed.x[1] == 0, TYPE_CHECKING or _coconut_assert_msg('observed.x[1] == 0', 'observed.x[1]', observed.x[1])  #176 (line in Coconut source)



def test_recursive_grammar():  #179 (line in Coconut source)
    # [1,[2,3]], counting the brackets
    @_coconut_tco  #181 (line in Coconut source)
    def nested() -> T.Any:  #181 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(number(), between((_coconut_op_U2a_U3e)(  #181 (line in Coconut source)
            char("["), modify((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())))), char("]"), sepBy(lazy(nested), char(","))))  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested, None, lambda: {"T": lambda: T})  #181 (line in Coconut source)


    assert run_state(nested(), "[1,[2,3]]") == Right(([1, [2, 3]], 206))  #185 (line in Coconut source)
    assert isLeft(run_state(nested(), "[1,[2,3]"))  #186 (line in Coconut source)



def test_deep_stacks():  #189 (line in Coconut source)
    many_items = ",".join(["1",] * 5000)  #190 (line in Coconut source)
    result: T.Any = run_state(sepBy(number(), char(",")), many_items)  #191 (line in Coconut source)
    assert result.x[1] == 5000, TYPE_CHECKING or _coconut_assert_msg('result.x[1] == 5000', 'result.x[1]', result.x[1])  #192 (line in Coconut source)



def test_a_plain_block_goes_on_in_a_transformer():  #195 (line in Coconut source)
    @do  #196 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "Parsec": lambda: not TYPE_CHECKING and Parsec, "str": lambda: not TYPE_CHECKING and str})  #197 (line in Coconut source)
    async def block() -> StateT[int, Parsec, str]:  #197 (line in Coconut source)
        # the first two are only parsers, until the block gets to modify
        await char("a")  #199 (line in Coconut source)
        rest = await many(char("b"))  #200 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: len(rest)}, 2, ())))  #201 (line in Coconut source)
        return pure(rest)  #202 (line in Coconut source)


    assert run_state(block(), "abb") == Right((["b", "b"], 2))  #204 (line in Coconut source)
    assert run_state(many(block()), "abbab") == Right(([["b", "b"], ["b",]], 3))  #205 (line in Coconut source)



def test_lexer():  #208 (line in Coconut source)
    spaces = L.space(space1, L.skipLineComment("//"), L.skipBlockComment("/*", "*/"))  #209 (line in Coconut source)
    lexeme: T.Any = _coconut_partial(L.lexeme, spaces)  #210 (line in Coconut source)
    assert run_state(many(lexeme(number())), "1 2 /* x */ 3 // y") == Right(  #211 (line in Coconut source)
        ([1, 2, 3], 6))  #212 (line in Coconut source)
    assert run_state(L.signed(spaces, number()), "- 5") == Right((-5, 5))  #214 (line in Coconut source)
    assert run_state(L.nonIndented(spaces, number()), "5") == Right((5, 5))  #215 (line in Coconut source)
    assert isLeft(run_state(L.nonIndented(spaces, number()), " 5"))  #216 (line in Coconut source)
    line = L.space((_coconut_op_U2a_U3e)(  #217 (line in Coconut source)
        string(" "), pure(())), (_coconut_op_U3c_U2a)(  #218 (line in Coconut source)
        pure(()), L.skipLineComment("#")),  #219 (line in Coconut source)
        L.skipBlockComment("/*", "*/"))  #220 (line in Coconut source)
    header: T.Any = L.lexeme(line, number()).__bind__(  #222 (line in Coconut source)
        lambda n: pure(L.IndentMany(nothing, lambda xs: pure((n, xs)), L.lexeme(line, number()))))  #223 (line in Coconut source)
    assert run_state(L.indentBlock(spaces, header), "1\n  2\n  3\n") == Right(  #225 (line in Coconut source)
        ((1, [2, 3]), 6))  #226 (line in Coconut source)



def test_errors():  #230 (line in Coconut source)
    err = raised(lambda: parse(T.cast(T.Any, number()), "", "1"))  #231 (line in Coconut source)
    assert (_coconut.isinstance)(err, TypeError)  #232 (line in Coconut source)
    assert "monad transformer" in str(err)  #233 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: label("x", T.cast(T.Any, 5))), TypeError)  #234 (line in Coconut source)
    assert parse(asParsec(pure(1)), "", "") == Right(1)  #235 (line in Coconut source)
    assert parse(evalStateT(get, 3), "", "") == Right(3)  #236 (line in Coconut source)
