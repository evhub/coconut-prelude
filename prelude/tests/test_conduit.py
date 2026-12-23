#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x543b7816

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_conduit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Conduit and Conduit, many of them from the conduit package's own test suite."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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

from prelude import do  #5 (line in Coconut source)
from prelude import even  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import show  #5 (line in Coconut source)
from prelude import bind  #5 (line in Coconut source)
from prelude import seqM  #5 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #5 (line in Coconut source)
from prelude import fmap  #5 (line in Coconut source)
from prelude import mconcat  #5 (line in Coconut source)
from prelude.Conduit import *  # NOQA (every name)  #24 (line in Coconut source)
from prelude.Conduit import _coconut_op_U2e_U7c  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U3d_U24_U3d  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U24_U24  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U24_U24_U2b  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U24_U24_U2b_U2b  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U24_U24_U2b_U2d  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U24_U3d_U2b  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U3d_U24_U24_U2b  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U3d_U24_U24_U2b_U2b  #25 (line in Coconut source)
from prelude.Conduit import _coconut_op_U3d_U24_U24_U2b_U2d  #25 (line in Coconut source)
from prelude.Conduit import lift  #25 (line in Coconut source)
from prelude.Control.Exception import throwIO  #29 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #30 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #31 (line in Coconut source)
from prelude.Control.Monad.State import get  #32 (line in Coconut source)
from prelude.Control.Monad.State import put  #32 (line in Coconut source)
from prelude.Control.Monad.State import modify  #32 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #32 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #33 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #34 (line in Coconut source)
from prelude.Data.Attoparsec.Text import decimal  #35 (line in Coconut source)
from prelude.Data.Attoparsec.Text import char  #35 (line in Coconut source)
from prelude.Data.Attoparsec.Text import sepBy  #35 (line in Coconut source)
from prelude.Data.Attoparsec.Text import endOfLine  #35 (line in Coconut source)
from prelude.Data.Attoparsec.Text import string  #35 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U3c_U3f_U3e  #35 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #36 (line in Coconut source)
from prelude.Data.ByteString.Builder import string7  #36 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import ParseError  #37 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import Position  #37 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import PositionRange  #37 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import conduitParser  #37 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import conduitParserEither  #37 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import sinkParser  #37 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import sinkParserEither  #37 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #40 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #41 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #41 (line in Coconut source)
from prelude.tests.helpers import raised  #42 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString.Char8 as A8  #43 (line in Coconut source)
import prelude.Data.Conduit.Combinators as C  #44 (line in Coconut source)
import prelude.Data.Conduit.List as CL  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def out(p: T.Any, xs: T.Any=()) -> list:  #48 (line in Coconut source)
    """What a conduit yields, given xs."""  #49 (line in Coconut source)
    return _coconut_tail_call_of(runConduitPure)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany(xs), p), sinkList))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(out)  #48 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def res(p: T.Any, xs: T.Any=()) -> T.Any:  #53 (line in Coconut source)
    """The result of a sink, given xs, and what it leaves."""  #54 (line in Coconut source)
    return _coconut_tail_call_of(runConduitPure)((_coconut_op_U2e_U7c)(yieldMany(xs), p.__bind__(lambda x: sinkList.__fmap__(lambda rest: (x, rest)))))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(res)  #53 (line in Coconut source)


def logging() -> T.Any:  #58 (line in Coconut source)
    log: T.List[T.Any] = []  #59 (line in Coconut source)
    return log, lambda x: IO(lambda: log.append(x))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logging)  #58 (line in Coconut source)


@do  #63 (line in Coconut source)
async def pairs() -> Conduit[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]:  #64 (line in Coconut source)
    x = await await_  #65 (line in Coconut source)
    y = await await_  #66 (line in Coconut source)
    _coconut_case_match_to_0 = (x, y)  #67 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #68 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #68 (line in Coconut source)
        a = _coconut_sentinel  #68 (line in Coconut source)
        b = _coconut_sentinel  #68 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #68 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #68 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #68 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #68 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #68 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_2[0]  #68 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_3[0]  #68 (line in Coconut source)
                _coconut_case_match_check_0 = True  #68 (line in Coconut source)
    if _coconut_case_match_check_0:  #68 (line in Coconut source)
        a = _coconut_match_set_name_a  #68 (line in Coconut source)
        b = _coconut_match_set_name_b  #68 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #68 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(a), Just(b)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
        await yield_((a, b))  #69 (line in Coconut source)
        return pairs()  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
        return pure(())  #72 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs)  #63 (line in Coconut source)


def test_fusing() -> None:  #75 (line in Coconut source)
    assert out((_coconut_op_U2e_U7c)(pairs(), takeC(2)), count()) == [(0, 1), (2, 3)] and out(pairs(), "abc") == [("a", "b"),]  #76 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3]), mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))), sumC)) == 12  #77 (line in Coconut source)
    assert (  #78 (line in Coconut source)
        runConduitPure((_coconut_op_U3d_U24_U3d)(yieldMany([1, 2]), sinkList)) == [1, 2] == runConduitPure(fuse(yieldMany([1, 2]), sinkList)))  #79 (line in Coconut source)
    assert (  #81 (line in Coconut source)
        connect(yieldMany([1, 2]), sinkList) == pure([1, 2])  #82 (line in Coconut source)
        and unIO((_coconut_op_U24_U24)(yieldMany([1,]), ((_coconut_op_U2e_U7c)(iterMC(lambda _: IO(lambda: None)), sumC)))) == 1)  #83 (line in Coconut source)
# fusing is associative, and nothing awaits from a source that has ended again
    assert out((_coconut_op_U2e_U7c)(((_coconut_op_U2e_U7c)(mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))), filterC((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())))), [1, 2, 3]) == [6, 8] == out((_coconut_op_U2e_U7c)(  #86 (line in Coconut source)
        mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), ((_coconut_op_U2e_U7c)(mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), filterC((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())))))), [1, 2, 3])  #87 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2a_U3e)(await_, await_)) == nothing == runConduitPure((_coconut_op_U2e_U7c)(yieldMany([]), ((_coconut_op_U2a_U3e)(await_, await_))))  #89 (line in Coconut source)
    assert (isinstance)(raised(lambda: runConduitPure(yield_(1))), TypeError)  #90 (line in Coconut source)
# (an iterator is kept for the next run)
    letters = yieldMany(iter("ab"))  #92 (line in Coconut source)
    assert [runConduitPure((_coconut_op_U2e_U7c)(letters, sinkList)) for _ in range(2)] == [["a", "b"],] * 2  #93 (line in Coconut source)
    assert (isinstance)(raised(lambda: runConduitPure(T.cast(T.Any, 1))), TypeError)  #94 (line in Coconut source)
    assert out((_coconut_op_U2a_U3e)(yield_(1), yield_(2))) == [1, 2] and out(mconcat([yield_(1), yield_(2)])) == [1, 2]  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fusing)  #75 (line in Coconut source)


def test_stack_safety() -> None:  #98 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany(range(20000)), mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), filterC(even)), lengthC)) == 10000  #99 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)(replicateMC(20000, IO(lambda: 1)), sumC))) == 20000  #100 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2a_U3e)((_coconut_op_U2e_U7c)(yieldMany(range(20000)), peekForever(dropC(1))), nullC)) is True  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stack_safety)  #98 (line in Coconut source)


def test_effects_are_in_order() -> None:  #104 (line in Coconut source)
    log, say = logging()  #105 (line in Coconut source)
    source = (T.cast(T.Any, seqM))(mconcat([(_coconut_op_U2a_U3e)(liftIO(say(f"made {n}")), yield_(n)) for n in range(3)]), liftIO(  #106 (line in Coconut source)
        say("end")))  #107 (line in Coconut source)
    unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(source, iterMC(lambda x: say(f"passed {x}"))), takeC(2)), mapM_C(lambda x: say(f"got {x}")))))  #109 (line in Coconut source)
# (the third one isn't needed)
    assert log == ["made 0", "passed 0", "got 0", "made 1", "passed 1", "got 1"]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects_are_in_order)  #104 (line in Coconut source)


def test_leftovers() -> None:  #114 (line in Coconut source)
    assert res((_coconut_op_U2a_U3e)(leftover(0), await_), [1,]) == (Just(0), [1,])  #115 (line in Coconut source)
    assert res((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(await_, leftover(5)), leftover(4)), [1, 2]) == ((), [4, 5, 2])  #116 (line in Coconut source)
# they're only for the next conduit in line
    assert runConduitPure((_coconut_op_U2e_U7c)(yieldMany([1, 2]), ((_coconut_op_U2a_U3e)(((_coconut_op_U2e_U7c)(yieldMany([3, 4]), ((_coconut_op_U2a_U3e)(await_, leftover(9))))), sinkList)))) == [1, 2]  #118 (line in Coconut source)
    assert runConduitPure(fuseReturnLeftovers(yieldMany([1, 2]), (_coconut_op_U2a_U3e)(leftover("b"), leftover("a")))) == ((), ["a", "b"])  #119 (line in Coconut source)
    back = fuseLeftovers(_coconut_partial(fmap, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (_coconut_op_U2a_U3e)(leftover(8), leftover(7)))  #120 (line in Coconut source)
    assert res(back, [1,]) == ((), [6, 7, 1])  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_leftovers)  #114 (line in Coconut source)


def test_fusing_both() -> None:  #124 (line in Coconut source)
    log, say = logging()  #125 (line in Coconut source)
    counted = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(yieldMany([1, 2, 3]), liftIO(say("end"))), pure("done"))  #126 (line in Coconut source)
    assert unIO(runConduit(fuseBoth(counted, headC))) == ("done", Just(1)) and log == ["end",]  #127 (line in Coconut source)
    assert unIO(runConduit(fuseBothMaybe(counted, headC))) == (nothing, Just(1)) and log == ["end",]  #128 (line in Coconut source)
    assert unIO(runConduit(fuseBothMaybe(counted, sumC))) == (Just("done"), 6)  #129 (line in Coconut source)
    assert unIO(runConduit(fuseUpstream(counted, sinkNull))) == "done"  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fusing_both)  #124 (line in Coconut source)


def test_resuming() -> None:  #133 (line in Coconut source)
    @do  #134 (line in Coconut source)
    async def body() -> IO[T.Any]:  #135 (line in Coconut source)
        rest, x = await ((_coconut_op_U24_U24_U2b)(yieldMany([1, 2, 3, 4, 5, 6]), CL.take(2)))  #136 (line in Coconut source)
# what a sink puts back is still there
        rest2, y = await ((_coconut_op_U24_U24_U2b_U2b)(rest, ((bind)(await_, (lambda x: (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(leftover(x.x), leftover(0)), pure(x)))))))  #138 (line in Coconut source)
        z = await ((_coconut_op_U24_U24_U2b_U2d)(rest2, CL.take(3)))  #139 (line in Coconut source)
        return pure((x, y, z))  #140 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #134 (line in Coconut source)


    assert unIO(body()) == ([1, 2], Just(3), [0, 3, 4])  #142 (line in Coconut source)
    rest: T.Any = (_coconut_op_U24_U3d_U2b)(sealConduitT(yieldMany([1, 2, 3])), mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))  #143 (line in Coconut source)
    first: T.Any = CL.uncons(rest)  #144 (line in Coconut source)
    assert first.x[0] == 2 and runConduitPure((_coconut_op_U2e_U7c)(unsealConduitT(rest), sinkList)) == [2, 4, 6]  #145 (line in Coconut source)
    assert (  #146 (line in Coconut source)
        CL.unconsEither(sealConduitT((_coconut_op_U2a_U3e)(yield_(1), pure("x")))).x[0] == 1  #147 (line in Coconut source)
        and CL.unconsEither(sealConduitT(pure("x"))) == Left("x"))  #148 (line in Coconut source)
    assert CL.uncons(sealConduitT(pure(()))) == nothing  #150 (line in Coconut source)

    @do  #152 (line in Coconut source)
    async def within() -> ConduitT:  #153 (line in Coconut source)
        rest, x = await ((_coconut_op_U3d_U24_U24_U2b)(mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), headC))  #154 (line in Coconut source)
        rest2, y = await ((_coconut_op_U3d_U24_U24_U2b_U2b)(rest, headC))  #155 (line in Coconut source)
        return pure((x, y)) if False else ((_coconut_op_U3d_U24_U24_U2b_U2d)(rest2, sinkList)).__fmap__(lambda z: (x, y, z))  #156 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(within, None, lambda: {"ConduitT": lambda: ConduitT})  #152 (line in Coconut source)


    assert runConduitPure((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3, 4]), within())) == (Just(2), Just(4), [6, 8])  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resuming)  #133 (line in Coconut source)


def test_zipping() -> None:  #161 (line in Coconut source)
    assert out(zipSources(yieldMany("abc"), yieldMany(count()))) == [("a", 0), ("b", 1), ("c", 2)]  #162 (line in Coconut source)
    assert out(sequenceSources([yieldMany("ab"), yieldMany("cde")])) == [["a", "c"], ["b", "d"]]  #163 (line in Coconut source)
    assert res(zipSinks(sumC, lengthC), [1, 2, 3]) == ((6, 3), [])  #164 (line in Coconut source)
# each keeps what it puts back for itself
    assert res(sequenceSinks([(_coconut_op_U2e_U7c)(takeC(1), sinkList), ((_coconut_op_U2a_U3e)(peekC, headC)).__fmap__(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x"))), sumC]), [4, 5]) == ([[4,], 4, 9], [])  #166 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_lambda_0 = (lambda total: (lambda n: total / n))  #167 (line in Coconut source)
    else:  #167 (line in Coconut source)
        def _coconut_lambda_0(total):  #167 (line in Coconut source)
            return lambda n: total / n  #167 (line in Coconut source)

    average = (_coconut_op_U3c_U2a_U3e)(ZipSink(sumC).__fmap__(((lambda total: (lambda n: total / n)) if TYPE_CHECKING else _coconut_lambda_0)), ZipSink(lengthC))  #167 (line in Coconut source)
    assert res(average.getZipSink, [1, 2, 3, 6])[0] == 3  #168 (line in Coconut source)
    both = (_coconut_op_U3c_U2a_U3e)(ZipConduit(mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__fmap__(const)), ZipConduit(concatMapC(lambda x: [x, x])))  #169 (line in Coconut source)
    assert out(both.getZipConduit, [1, 2, 3]) == [2, 1, 1, 3, 2, 2, 4, 3, 3]  #170 (line in Coconut source)
    assert out(sequenceConduits({"a": mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), "b": pure(5)}).__fmap__(const(())), [1,]) == [2,]  #171 (line in Coconut source)
    assert out(mergeSource(yieldMany(count())), "ab") == [(0, "a"), (1, "b")]  #172 (line in Coconut source)
    assert out((_coconut_op_U2a_U3e)(mergeSource(yieldMany([1,])), mapC(lambda x: x)), "ab") == [(1, "a"), "b"]  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zipping)  #161 (line in Coconut source)


def test_passthrough() -> None:  #176 (line in Coconut source)
    log, say = logging()  #177 (line in Coconut source)
    p = passthroughSink(CL.take(2), say)  #178 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3]), p), sinkList))) == [1, 2, 3] and log == [[1, 2],]  #179 (line in Coconut source)
    assert (  #180 (line in Coconut source)
        unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3]), passthroughSink(sumC, say)), sinkList))) == [1, 2, 3] and log[-1] == 6)  #181 (line in Coconut source)
# the sink gets as much as whatever is downstream
    assert unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3]), passthroughSink(CL.take(1), say)), CL.take(1)))) == [1,]  #184 (line in Coconut source)
    assert unIO(sourceToList((_coconut_op_U2a_U3e)(yieldMany([1, 2]), liftIO(say("x"))))) == [1, 2] and log[-1] == "x"  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_passthrough)  #176 (line in Coconut source)


def test_mapping() -> None:  #188 (line in Coconut source)
    assert out(mapOutput((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), yieldMany([1, 2]))) == [2, 3]  #189 (line in Coconut source)
    assert out(mapOutputMaybe(lambda x: Just(x + 1) if x > 1 else nothing, yieldMany([1, 2]))) == [3,]  #190 (line in Coconut source)
    peeking = (bind)(peekC, (lambda x: headC.__fmap__(lambda y: (x, y))))  #191 (line in Coconut source)
    assert res(mapInput(str, _coconut_base_compose(int, (Just, 0, False)), peeking), [1, 2]) == ((Just("1"), Just("1")), [2,])  #192 (line in Coconut source)
    assert res(mapInputM(_coconut_base_compose(str, (pure, 0, False)), _coconut_base_compose(int, (Just, 0, False), (pure, 0, False)), (_coconut_op_U3c_U2a)(headC, leftover("7"))), [1, 2]) == (Just("1"), [7, 2])  #193 (line in Coconut source)
# (transPipe starts the state again for each part of the conduit)
    counting = awaitForever(lambda x: (bind)(lift((_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), get)), (lambda n: yield_((n, x)))))  #195 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany("ab"), transPipe(_coconut_complex_partial(evalStateT, {1: 0}, 2, ()), counting)), sinkList)) == [  #196 (line in Coconut source)
        (1, "a"), (1, "b")]  #197 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany("ab"), evalStateC(0, counting)), sinkList)) == [(1, "a"), (2, "b")]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapping)  #188 (line in Coconut source)


def test_exceptions() -> None:  #202 (line in Coconut source)
    failing = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(yield_(1), liftIO(throwIO(ValueError("oh no")))), yield_(2))  #203 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)(catchC(failing, lambda e: yield_(str(e))), sinkList))) == [1, "oh no"]  #204 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _coconut_lambda_1(e: KeyError):  #205 (line in Coconut source)
        return _coconut_tail_call_of(yield_)("no")  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"KeyError": lambda: KeyError})  #205 (line in Coconut source)



    handler = _coconut_lambda_1  #205 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runConduit((_coconut_op_U2e_U7c)(handleC(handler, failing), sinkList)))), ValueError)  #206 (line in Coconut source)
    result: T.Any = unIO(runConduit(fuseUpstream(tryC(failing), sinkNull)))  #207 (line in Coconut source)
    assert (isinstance)(result, Left) and str(result.x) == "oh no"  #208 (line in Coconut source)
    assert unIO(runConduit(tryC(pure(3)))) == Right(3)  #209 (line in Coconut source)
# an exception from downstream isn't its business
    downstream = (_coconut_op_U2e_U7c)(catchC(yield_(1), lambda _: yield_(2)), mapM_C(lambda _: throwIO(ValueError("later"))))  #211 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runConduit(downstream))), ValueError)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #202 (line in Coconut source)


def test_brackets() -> None:  #215 (line in Coconut source)
    log, say = logging()  #216 (line in Coconut source)
    source = (_coconut_op_U2a_U3e)(bracketP((_coconut_op_U2a_U3e)(say("open"), pure(3)), lambda n: say(f"close {n}"), lambda n: yieldMany(range(n))), liftIO(say("after")))  #217 (line in Coconut source)
    assert unIO(runConduitRes((_coconut_op_U2e_U7c)(source, sinkList))) == [0, 1, 2] and log == ["open", "close 3", "after"]  #218 (line in Coconut source)
# it's closed at the end if it's not needed anymore
    assert unIO(runConduitRes((_coconut_op_U3c_U2a)(((_coconut_op_U2e_U7c)(source, headC)), liftIO(say("done"))))) == Just(0)  #220 (line in Coconut source)
    assert log[3:] == ["open", "done", "close 3"]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_brackets)  #215 (line in Coconut source)


def test_transformers() -> None:  #224 (line in Coconut source)
    @do  #225 (line in Coconut source)
    async def body() -> Conduit[T.Any, T.Any]:  #226 (line in Coconut source)
        s = await get  #227 (line in Coconut source)
        await put(s + 1)  #228 (line in Coconut source)
        return yield_(s)  #229 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"Conduit": lambda: Conduit, "T": lambda: T})  #225 (line in Coconut source)


    assert runConduitPure(fuseBoth(runStateC(5, (_coconut_op_U2a_U3e)(body(), body())), sinkList)) == (((), 7), [5, 6])  #231 (line in Coconut source)
    assert runConduitPure(fuseBoth(execStateC(5, body()), sinkNull))[0] == 6  #232 (line in Coconut source)
    into = stateC(lambda s: (_coconut_op_U2a_U3e)(yield_(s), pure(("r", s + 1))))  #233 (line in Coconut source)
    assert unIO(runStateT(runConduit(fuseUpstream(into, sinkNull)), 1)) == ("r", 2)  #234 (line in Coconut source)
    assert out(runReaderC(3, (bind)(lift(ask), yield_))) == [3,] and out(runReaderC(3, readerC(yield_))) == [3,]  #235 (line in Coconut source)
    told = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(tell(["a",]), yield_(1)), tell(["b",]))  #236 (line in Coconut source)
    assert runConduitPure(fuseBoth(runWriterC(told), sinkList)) == (((), ["a", "b"]), [1,])  #237 (line in Coconut source)
    assert runConduitPure(fuseUpstream(execWriterC(writerC(pure((1, "w")))), sinkNull)) == "w"  #238 (line in Coconut source)
    bad = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(yield_(1), lift(throwError("no"))), yield_(2))  #239 (line in Coconut source)
    assert runConduitPure(fuseBoth(runExceptC(bad), sinkList)) == (Left("no"), [1,])  #240 (line in Coconut source)
    assert runConduitPure(fuseBoth(runExceptC(catchExceptC(bad, yield_)), sinkList)) == (Right(()), [1, "no"])  #241 (line in Coconut source)
    assert runExceptT(runConduit(exceptC(pure(Left("e"))))) == pure(Left("e"))  #242 (line in Coconut source)
    assert runConduitPure(runMaybeC(maybeC(pure(nothing)))) == nothing and runConduitPure(runMaybeC(pure(1))) == Just(  #243 (line in Coconut source)
        1)  #244 (line in Coconut source)
    rws = rwsC(lambda r, s: (_coconut_op_U2a_U3e)(yield_(r), pure((s, s + 1, "w"))))  #246 (line in Coconut source)
    assert runConduitPure(fuseBoth(runRWSC(1, 2, rws), sinkList)) == ((2, 3, "w"), [1,])  #247 (line in Coconut source)
    assert runConduitPure(fuseUpstream(evalRWSC(1, 2, rws), sinkNull)) == (2, "w")  #248 (line in Coconut source)
    assert runConduitPure(fuseUpstream(execRWSC(1, 2, rws), sinkNull)) == (3, "w")  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformers)  #224 (line in Coconut source)


def test_sources() -> None:  #252 (line in Coconut source)
    assert out(unfoldC(lambda n: Just((n, n - 1)) if n else nothing, 3)) == [3, 2, 1]  #253 (line in Coconut source)
    assert out(enumFromToC(1, 3)) == [1, 2, 3] == out((_coconut_op_U2e_U7c)(iterateC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1), takeC(3))) and out(replicateC(2, "a")) == [  #254 (line in Coconut source)
        "a", "a"]  #255 (line in Coconut source)
    assert out((_coconut_op_U2e_U7c)(repeatC(1), takeC(2))) == [1, 1] and out(yieldM(pure(1))) == [1,]  #257 (line in Coconut source)
    numbers = iter(range(9))  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        unIO(runConduit((_coconut_op_U2e_U7c)(repeatWhileMC(IO(lambda: next(numbers)), (_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), sinkList))) == [0, 1, 2] and next(numbers) == 4)  #260 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(repeatMC(IO(lambda: next(numbers))), takeC(2)), sinkList))) == [5, 6]  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sources)  #252 (line in Coconut source)


def test_folds() -> None:  #265 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _coconut_lambda_2(x: int, s: int):  #266 (line in Coconut source)
        if x < 3:  #266 (line in Coconut source)
            return _coconut_tail_call_of(Right)(s + x)  #266 (line in Coconut source)
        return _coconut_tail_call_of(Left)(s)  #266 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #266 (line in Coconut source)



    small = _coconut_lambda_2  #266 (line in Coconut source)
    assert res(foldlC((_coconut_minus), 10), [1, 2]) == (7, []) and res(foldlCE((_coconut_minus), 10), [[1,], [2, 3]]) == (4, [])  #267 (line in Coconut source)
    assert (  #268 (line in Coconut source)
        res(foldC, ["a", "b"])[0] == "ab"  #269 (line in Coconut source)
        and res(foldCE, [["a", "b"], ["c",]])[0] == "abc"  #270 (line in Coconut source)
        and res(C.foldl1(max), [1, 3, 2])[0] == Just(3))  #271 (line in Coconut source)
    assert (  #273 (line in Coconut source)
        res(foldMapC(str), [1, 2])[0]  #274 (line in Coconut source)
        == "12"  #275 (line in Coconut source)
        == res(foldMapCE(str), [[1,], [2,]])[0]  #276 (line in Coconut source)
        == res(foldMapMC(_coconut_base_compose(str, (pure, 0, False))), [1, 2])[0])  #277 (line in Coconut source)
    assert (  #279 (line in Coconut source)
        res(foldMC(lambda acc, x: pure(acc + x), 0), [1, 2])[0]  #280 (line in Coconut source)
        == 3  #281 (line in Coconut source)
        == res(foldMCE(lambda acc, x: pure(acc + x), 0), [[1, 2],])[0])  #282 (line in Coconut source)
    assert res(C.foldWhile(small, 0), [1, 2, 3, 4]) == (Left(3), [4,])  #284 (line in Coconut source)
    chunks = [[1, 2], [], [3,]]  #285 (line in Coconut source)
    assert [res(p, [2, 3, 1])[0] for p in (sumC, productC, lengthC, maximumC, minimumC, lastC)] == [  #286 (line in Coconut source)
        6, 6, 3, Just(3), Just(1), Just(1)]  #287 (line in Coconut source)
    assert [res(p, chunks)[0] for p in (sumCE, productCE, lengthCE, maximumCE, minimumCE, lastCE)] == [  #289 (line in Coconut source)
        6, 6, 3, Just(3), Just(1), Just(3)]  #290 (line in Coconut source)
    assert [res(p)[0] for p in (sumC, productC, lengthC, maximumC, minimumC, lastC)] == [  #292 (line in Coconut source)
        0, 1, 0, nothing, nothing, nothing]  #293 (line in Coconut source)
    assert res(lengthIfC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3])[0] == 2 == res(lengthIfCE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), chunks)[0] and res(lastDefC(0))[0] == 0  #295 (line in Coconut source)
    assert res(asumC, [nothing, Just(1), Just(2)])[0] == Just(1)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #265 (line in Coconut source)


def test_searches() -> None:  #299 (line in Coconut source)
    assert res(findC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3]) == (Just(2), [3,]) and res(findC((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ()))), [1,]) == (nothing, [])  #300 (line in Coconut source)
    assert res(anyC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3]) == (True, [3,]) and res(allC((_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ()))), [1, 2, 3]) == (False, [3,])  #301 (line in Coconut source)
    assert res(allCE((_coconut_complex_partial(_coconut.operator.lt, {1: 4}, 2, ()))), [[1,], [2, 3]])[0] and not res(anyCE((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ()))), [[1,], [2, 3]])[0]  #302 (line in Coconut source)
    assert (  #303 (line in Coconut source)
        (res(andC, [True, False])[0], res(orC, [True, False])[0], res(andCE, [[True,],])[0], res(orCE, [[False,],])[0])  #304 (line in Coconut source)
        == (False, True, True, False))  #305 (line in Coconut source)
    assert (res(elemC(1), [1, 2])[0], res(notElemC(1), [1, 2])[0]) == (True, False)  #307 (line in Coconut source)
    assert (res(elemCE("a"), ["ba", "c"]), res(notElemCE("a"), ["c",])[0]) == ((True, ["c",]), True)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_searches)  #299 (line in Coconut source)


def test_heads() -> None:  #311 (line in Coconut source)
    assert res(headC, [1, 2]) == (Just(1), [2,]) and res(headC) == (nothing, []) and res(headDefC(5)) == (5, [])  #312 (line in Coconut source)
    assert res(headCE, ["", "ab", "c"]) == (Just("a"), ["b", "c"]) and res(headCE, ["a",]) == (Just("a"), [])  #313 (line in Coconut source)
    assert (  #314 (line in Coconut source)
        res(peekC, [1, 2]) == (Just(1), [1, 2])  #315 (line in Coconut source)
        and res(peekC) == (nothing, [])  #316 (line in Coconut source)
        and res(peekCE, ["", "ab"]) == (Just("a"), ["ab",]))  #317 (line in Coconut source)
    assert (  #319 (line in Coconut source)
        res(nullC, [1,]) == (False, [1,])  #320 (line in Coconut source)
        and res(nullC) == (True, [])  #321 (line in Coconut source)
        and res(nullCE, ["", "a"]) == (False, ["a",])  #322 (line in Coconut source)
        and res(nullCE, ["",])[0])  #323 (line in Coconut source)
    assert res(awaitNonNull, ["", "a"]) == (Just("a"), [])  #325 (line in Coconut source)
    assert res(dropC(2), [1, 2, 3]) == ((), [3,]) and res(dropCE(3), ["ab", "cd", "e"]) == ((), ["d", "e"])  #326 (line in Coconut source)
    assert res(dropWhileC((_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ()))), [1, 2, 1]) == ((), [2, 1]) and res(dropWhileCE((_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), ["aa", "ab", "c"]) == (  #327 (line in Coconut source)
        (), ["b", "c"])  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heads)  #311 (line in Coconut source)


def test_taking() -> None:  #332 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(takeC(2), headC), [1, 2, 3]) == (Just(1), [2, 3]) and res(takeExactlyC(2, headC), [1, 2, 3]) == (  #333 (line in Coconut source)
        Just(1), [3,])  #334 (line in Coconut source)
    assert out(takeCE(3), ["ab", "cd"]) == ["ab", "c"] and res((_coconut_op_U2e_U7c)(takeCE(3), sinkList), ["ab", "cd"]) == (  #336 (line in Coconut source)
        ["ab", "c"], ["d",])  #337 (line in Coconut source)
    assert res(takeExactlyCE(3, headCE), ["ab", "cd"]) == (Just("a"), ["d",])  #339 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(takeWhileC((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), sinkList), [1, 2, 3, 1]) == ([1, 2], [3, 1])  #340 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(takeWhileCE((_coconut_complex_partial(_coconut.operator.ne, {1: "b"}, 2, ()))), sinkList), ["aa", "ab", "c"]) == (["aa", "a"], ["b", "c"])  #341 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(mapWhileC(lambda x: Just(x + 1) if x < 3 else nothing), sinkList), [1, 2, 3]) == ([2, 3], [3,])  #342 (line in Coconut source)
    assert res(lineC(sinkLazy), ["ab", "c\nd", "e"]) == ("abc", ["d", "e"]) and res(lineC(headCE), ["ab", "c\n"]) == (  #343 (line in Coconut source)
        Just("a"), [])  #344 (line in Coconut source)
    assert res(lineAsciiC(sinkLazy), [b"ab\ncd",]) == (b"ab", [b"cd",])  #346 (line in Coconut source)
    assert out(peekForever((bind)(CL.take(2), yield_)), [1, 2, 3]) == [[1, 2], [3,]]  #347 (line in Coconut source)
    assert out(peekForeverE((bind)(lineC(sinkLazy), yield_)), ["a\nb", "", "c\n", ""]) == ["a", "bc"]  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking)  #332 (line in Coconut source)


def test_elements() -> None:  #351 (line in Coconut source)
    assert out(mapCE((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [[1, 2], [3,]]) == [[2, 3], [4,]] and out(omapCE(str.upper), ["ab",]) == ["AB",]  #352 (line in Coconut source)
    assert out(concatC, ["ab", "c"]) == ["a", "b", "c"] and out(concatMapC(range), [2, 3]) == [0, 1, 0, 1, 2]  #353 (line in Coconut source)
    assert out(concatMapCE((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), ["ab",]) == ["aabb",]  #354 (line in Coconut source)
    assert out(filterC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3] and out(filterCE((_coconut_complex_partial(_coconut.operator.ne, {1: "a"}, 2, ()))), ["abc", "a"]) == ["bc", ""]  #355 (line in Coconut source)
    assert out(filterCE((_coconut_complex_partial(_coconut.operator.gt, {1: 97}, 2, ()))), [b"abc",]) == [b"bc",] and out(filterCE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [[1, 2],]) == [[2,],]  #356 (line in Coconut source)
    keep = _coconut_base_compose((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (pure, 0, False))  #357 (line in Coconut source)
    assert (  #358 (line in Coconut source)
        out(filterMC(keep), [1, 2]) == [2,]  #359 (line in Coconut source)
        and out(filterMCE(keep), [[1, 2, 3],]) == [[2, 3],]  #360 (line in Coconut source)
        and out(filterMCE(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.gt, {1: 97}, 2, ())), (pure, 0, False))), [b"ab",]) == [b"b",])  #361 (line in Coconut source)
    assert out(mapMC(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (pure, 0, False))), [1,]) == [2,] and out(mapMCE(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (pure, 0, False))), [[1, 2],]) == [[2, 3],]  #363 (line in Coconut source)
    assert out(concatMapMC(_coconut_base_compose(range, (pure, 0, False))), [2,]) == [0, 1]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_elements)  #351 (line in Coconut source)


def test_states() -> None:  #367 (line in Coconut source)
    assert (  #368 (line in Coconut source)
        out(scanlC((_coconut.operator.add), 0), [1, 2, 3]) == [0, 1, 3, 6] == out(scanlMC(lambda x, y: pure(x + y), 0), [1, 2, 3])  #369 (line in Coconut source)
        and out(scanlC((_coconut.operator.add), 0)) == [0,])  #370 (line in Coconut source)
    step = lambda x, s: Right((s + x, x * 2)) if x < 3 else Left(100)  #372 (line in Coconut source)
    assert runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3, 4]), mapAccumWhileC(step, 0)), sinkList)) == (100, [2, 4])  #373 (line in Coconut source)
    assert runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), mapAccumWhileMC(lambda x, s: pure(step(x, s)), 0)), sinkList)) == (  #374 (line in Coconut source)
        3, [2, 4])  #375 (line in Coconut source)
    assert out(concatMapAccumC(lambda x, s: (s + x, [s, x]), 0), [1, 2]) == [0, 1, 1, 2]  #377 (line in Coconut source)
    assert out(intersperseC(0), [1, 2, 3]) == [1, 0, 2, 0, 3] and out(intersperseC(0)) == []  #378 (line in Coconut source)
    assert out(slidingWindowC(2), [1, 2, 3, 4]) == [[1, 2], [2, 3], [3, 4]] and out(slidingWindowC(5), [1, 2]) == [  #379 (line in Coconut source)
        [1, 2],]  #380 (line in Coconut source)
    assert (  #382 (line in Coconut source)
        res(  #383 (line in Coconut source)
            mapAccumS(lambda a, s: ((_coconut_op_U2e_U7c)(mapC((_coconut_complex_partial(_coconut.operator.mul, {1: a}, 2, ()))), CL.take(a))).__fmap__(lambda xs: s + xs), [], yieldMany(count(1))), range(4)  #384 (line in Coconut source)
        )[0]  #385 (line in Coconut source)
        == [1, 4, 6, 12, 15, 18])  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_states)  #367 (line in Coconut source)


def test_chunks() -> None:  #390 (line in Coconut source)
    assert (  #391 (line in Coconut source)
        out(conduitVector(2), [1, 2, 3]) == [(1, 2), (3,)]  #392 (line in Coconut source)
        and res(sinkVectorN(2), [1, 2, 3]) == ((1, 2), [3,])  #393 (line in Coconut source)
        and res(sinkVector, [1,])[0] == (1,))  #394 (line in Coconut source)
    assert out(chunksOfCE(2), ["abc", "", "de", "f", "g"]) == ["ab", "cd", "ef", "g"]  #396 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(chunksOfExactlyCE(2), sinkList), ["a", "bc"]) == (["ab",], ["c",])  #397 (line in Coconut source)
    assert out(linesUnboundedC, ["ab\nc", "d\n\ne"]) == ["ab", "cd", "", "e"] and out(linesUnboundedC, ["a\n",]) == [  #398 (line in Coconut source)
        "a",]  #399 (line in Coconut source)
    assert out(linesUnboundedAsciiC, [b"a\nb",]) == [b"a", b"b"]  #401 (line in Coconut source)
    assert out(unlinesC, ["a", "b"]) == ["a\n", "b\n"] and out(unlinesAsciiC, [b"a",]) == [b"a\n",]  #402 (line in Coconut source)
    assert res(sinkLazy, ["a", "b"])[0] == "ab" and res(sinkLazyBuilder, [string7("a"), string7("b")])[0] == b"ab"  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chunks)  #390 (line in Coconut source)


def test_text() -> None:  #406 (line in Coconut source)
    assert out(encodeUtf8C, ["é",]) == [b"\xc3\xa9",] and out(decodeUtf8C, [b"a\xc3", b"\xa9b"]) == ["a", "éb"]  #407 (line in Coconut source)
    assert (  #408 (line in Coconut source)
        out(decodeUtf8C, [b"a\xc3",]) == ["a", "\ufffd"]  #409 (line in Coconut source)
        and (isinstance)(raised(lambda: out(decodeUtf8C, [b"\xff",])), UnicodeError))  #410 (line in Coconut source)
    assert out(decodeUtf8LenientC, [b"a\xff", b"b"]) == ["a\ufffd", "b"]  #412 (line in Coconut source)
    assert out(builderToByteString, [byteString(b"a"), byteString(b"")]) == [b"a",]  #413 (line in Coconut source)
    assert out(builderToByteStringFlush, [Chunk(byteString(b"a")), Flush_()]) == [Chunk(b"a"), Flush_()]  #414 (line in Coconut source)
    assert show([Chunk(1), Flush_()]) == "[Chunk 1,Flush]" and Chunk(1).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == Chunk(2)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #406 (line in Coconut source)


def test_files(tmp_path: T.Any, capsys: T.Any) -> None:  #418 (line in Coconut source)
    path = str(tmp_path / "a.txt")  #419 (line in Coconut source)
    copy = str(tmp_path / "b.txt")  #420 (line in Coconut source)
    data = b"line\n" * 20000  #421 (line in Coconut source)
    unIO(runConduitRes((_coconut_op_U2e_U7c)(yieldMany([data, b"end"]), sinkFile(path))))  #422 (line in Coconut source)
    unIO(runConduitRes((_coconut_op_U2e_U7c)(sourceFile(path), sinkFileCautious(copy))))  #423 (line in Coconut source)
    assert (tmp_path / "b.txt").read_bytes() == data + b"end" and len(list(tmp_path.iterdir())) == 2  #424 (line in Coconut source)
    assert unIO(runConduitRes((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(sourceFile(path), decodeUtf8C), linesUnboundedC), lengthC))) == 20001  #425 (line in Coconut source)
# a cautious one leaves the file alone if something fails
    failing = (_coconut_op_U2e_U7c)(((_coconut_op_U2a_U3e)(yield_(b"x"), liftIO(throwIO(ValueError("no"))))), sinkFileCautious(copy))  #427 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runConduitRes(failing))), ValueError)  #428 (line in Coconut source)
    assert (tmp_path / "b.txt").read_bytes() == data + b"end" and len(list(tmp_path.iterdir())) == 2  #429 (line in Coconut source)
    assert unIO(withSourceFile(path, lambda source: runConduit((_coconut_op_U2e_U7c)(source, lengthCE)))) == len(data) + 3  #430 (line in Coconut source)
    unIO(withSinkFile(path, lambda sink: runConduit((_coconut_op_U2e_U7c)(yield_(b"new"), sink))))  #431 (line in Coconut source)
    unIO(withSinkFileBuilder(copy, lambda sink: runConduit((_coconut_op_U2e_U7c)(yield_(byteString(b"built")), sink))))  #432 (line in Coconut source)
    assert ((tmp_path / "a.txt").read_bytes(), (tmp_path / "b.txt").read_bytes()) == (b"new", b"built")  #433 (line in Coconut source)
    unIO(withSinkFileCautious(copy, lambda sink: runConduit((_coconut_op_U2e_U7c)(yield_(b"again"), sink))))  #434 (line in Coconut source)
    assert (tmp_path / "b.txt").read_bytes() == b"again"  #435 (line in Coconut source)

    @do  #437 (line in Coconut source)
    async def temporary() -> ResourceT:  #438 (line in Coconut source)
        name = await runConduit((_coconut_op_U2e_U7c)(yield_(b"tmp"), sinkTempFile(str(tmp_path), "t.txt")))  #439 (line in Coconut source)
        return runConduit((_coconut_op_U2e_U7c)(sourceFile(name), sinkList)).__fmap__(lambda x: (name, x))  #440 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(temporary, None, lambda: {"ResourceT": lambda: ResourceT})  #437 (line in Coconut source)


    name, contents = unIO(runResourceT(temporary()))  #442 (line in Coconut source)
    assert contents == [b"tmp",] and name.startswith(str(tmp_path)) and len(list(tmp_path.iterdir())) == 2  #443 (line in Coconut source)
    (tmp_path / "d").mkdir()  #444 (line in Coconut source)
    (tmp_path / "d" / "c.txt").write_text("c")  #445 (line in Coconut source)
    assert sorted(unIO(runConduitRes((_coconut_op_U2e_U7c)(sourceDirectory(str(tmp_path)), sinkList)))) == sorted(  #446 (line in Coconut source)
        map(str, tmp_path.iterdir()))  #447 (line in Coconut source)
    deep = unIO(runConduitRes((_coconut_op_U2e_U7c)(sourceDirectoryDeep(False, str(tmp_path)), sinkList)))  #449 (line in Coconut source)
    assert sorted(deep) == [path, copy, str(tmp_path / "d" / "c.txt")]  #450 (line in Coconut source)
    unIO(runConduit((_coconut_op_U2e_U7c)(yieldMany([1, "a"]), printC)))  #451 (line in Coconut source)
    assert capsys.readouterr().out == '1\n"a"\n'  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #418 (line in Coconut source)


def test_list_module() -> None:  #455 (line in Coconut source)
    assert res(CL.take(2), [1, 2, 3]) == ([1, 2], [3,]) and res((_coconut_op_U2e_U7c)(CL.isolate(2), CL.consume), [1, 2, 3]) == ([1, 2], [3,])  #456 (line in Coconut source)
    assert res(CL.fold((_coconut.operator.add), 0), [1, 2])[0] == 3 and out(CL.sourceNull) == [] and out(CL.sourceList([1,])) == [1,]  #457 (line in Coconut source)
    until = lambda n: Right((n, n + 1)) if n < 3 else Left("end")  #458 (line in Coconut source)
    assert runConduitPure(fuseBoth(CL.unfoldEither(until, 1), sinkList)) == ("end", [1, 2])  #459 (line in Coconut source)
    assert runConduitPure(fuseBoth(CL.unfoldEitherM(_coconut_base_compose(until, (pure, 0, False)), 1), sinkList)) == ("end", [1, 2])  #460 (line in Coconut source)
    assert out(CL.unfoldM(lambda n: pure(Just((n, n - 1)) if n else nothing), 2)) == [2, 1]  #461 (line in Coconut source)
    half = lambda n: Just(n // 2) if n % 2 == 0 else nothing  #462 (line in Coconut source)
    assert (  #463 (line in Coconut source)
        out(CL.mapMaybe(half), [1, 2, 4]) == [1, 2] == out(CL.mapMaybeM(_coconut_base_compose(half, (pure, 0, False))), [1, 2, 4])  #464 (line in Coconut source)
        and out(CL.catMaybes, [Just(1), nothing]) == [1,])  #465 (line in Coconut source)
    total = lambda x, s: (s + x, (s, x))  #467 (line in Coconut source)
    assert runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), CL.mapAccum(total, 0)), sinkList)) == (3, [(0, 1), (1, 2)])  #468 (line in Coconut source)
    assert (  #469 (line in Coconut source)
        out(CL.scanl(total, 0), [1, 2]) == [(0, 1), (1, 2)] == out(CL.scanlM(lambda x, s: pure(total(x, s)), 0), [1, 2]))  #470 (line in Coconut source)
    assert runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), CL.scan((_coconut.operator.add), 0)), sinkList)) == (3, [1, 3])  #472 (line in Coconut source)
    assert runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), CL.scanM(lambda x, y: pure(x + y), 0)), sinkList)) == (3, [1, 3])  #473 (line in Coconut source)
    assert out(CL.chunksOf(2), [1, 2, 3]) == [[1, 2], [3,]] and (isinstance)(raised(lambda: CL.chunksOf(0)), ValueError)  #474 (line in Coconut source)
    assert out(CL.groupBy((_coconut.operator.eq)), "aabcc") == [["a", "a"], ["b",], ["c", "c"]] and out(CL.groupBy((_coconut.operator.eq))) == []  #475 (line in Coconut source)
    assert out(CL.groupOn1((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ()))), [1, 3, 2]) == [(1, [3,]), (2, [])] and out(CL.groupOn((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ()))), [1, 3, 2]) == [  #476 (line in Coconut source)
        NonEmpty(1, [3,]), NonEmpty(2, [])]  #477 (line in Coconut source)
    assert out(CL.sequence(CL.take(2)), [1, 2, 3]) == [[1, 2], [3,]]  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_module)  #455 (line in Coconut source)


def test_attoparsec() -> None:  #482 (line in Coconut source)
    numbers = (sepBy)(decimal, char(","))  #483 (line in Coconut source)
    assert res(sinkParser(numbers), ["1,2", "3,4;x", "y"]) == ([1, 23, 4], [";x", "y"])  #484 (line in Coconut source)
    assert res(sinkParser(numbers))[0] == [] and res(sinkParser(A8.takeByteString, empty=b""))[0] == b""  #485 (line in Coconut source)
    lines = (_coconut_op_U3c_U2a)(decimal, endOfLine)  #486 (line in Coconut source)
    assert out(conduitParser(lines), ["12\n3", "4\n"]) == [  #487 (line in Coconut source)
        (PositionRange(Position(1, 1, 0), Position(2, 1, 3)), 12),  #488 (line in Coconut source)
        (PositionRange(Position(2, 1, 3), Position(3, 1, 6)), 34)]  #489 (line in Coconut source)
    assert (  #491 (line in Coconut source)
        show(Position(1, 2, 3)) == "1:2 (3)"  #492 (line in Coconut source)
        and show(PositionRange(Position(1, 1, 0), Position(2, 1, 3))) == "1:1 (0)-2:1 (3)")  #493 (line in Coconut source)
    assert [(isinstance)(r, Right) for r in out(conduitParserEither(lines), ["1\n2\nx\n3\n",])] == [True, True, False]  #495 (line in Coconut source)
    error: T.Any = res(sinkParserEither((_coconut_op_U2a_U3e)(string("a\nbc"), ((_coconut_op_U3c_U3f_U3e)(char("d"), "dee")))), ["a\n", "bce"])[0].x  #496 (line in Coconut source)
    assert (error.errorContexts, error.errorPosition) == (["dee", "'d'"], Position(2, 3, 4))  #497 (line in Coconut source)
    assert str(error) == "2:3 (4): dee > 'd' > Failed reading: satisfy"  #498 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runConduit((_coconut_op_U2e_U7c)(yield_("x"), sinkParser(decimal))))), ParseError)  #499 (line in Coconut source)
    assert (isinstance)(raised(lambda: runConduitPure((_coconut_op_U2e_U7c)(yield_("x"), sinkParser(decimal)))), ParseError)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_attoparsec)  #482 (line in Coconut source)


def test_chunking_laws() -> None:  #503 (line in Coconut source)
    def same(chunks: T.List[T.List[bool]], n: int) -> bool:  #504 (line in Coconut source)
        text = ["".join(("a\n"[x] for x in chunk)) for chunk in chunks]  #505 (line in Coconut source)
        whole = "".join(text)  #506 (line in Coconut source)
        return (  #507 (line in Coconut source)
            out(linesUnboundedC, text) == whole.split("\n")[:-1 if whole.endswith("\n") or not whole else None]  #508 (line in Coconut source)
            and "".join(out(takeCE(n), text)) == whole[:max(n, 0)]  #509 (line in Coconut source)
            and out(chunksOfCE(abs(n) + 1), text) == [  #510 (line in Coconut source)
                whole[i:i + abs(n) + 1] for i in range(0, len(whole), abs(n) + 1)]  #511 (line in Coconut source)
            and "".join(res(dropCE(n), text)[1]) == whole[max(n, 0):])  #513 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"T": lambda: T, "bool": lambda: bool, "int": lambda: int})  #504 (line in Coconut source)


    assert isSuccess(unIO(quickCheckResult(same)))  #516 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chunking_laws)  #503 (line in Coconut source)
