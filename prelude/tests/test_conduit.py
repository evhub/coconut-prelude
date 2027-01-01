#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc14c0dc0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_conduit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Conduit and Conduit, many of them from the conduit package's own test suite."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Conduit")  # NOQA (every name)  #24 (line in Coconut source)
from prelude.Conduit import *  # NOQA (every name)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #24 (line in Coconut source)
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
from prelude.Control.Exception import throwIO  #35 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #36 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #37 (line in Coconut source)
from prelude.Control.Monad.State import get  #38 (line in Coconut source)
from prelude.Control.Monad.State import put  #38 (line in Coconut source)
from prelude.Control.Monad.State import modify  #38 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #38 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #39 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #40 (line in Coconut source)
from prelude.Data.Attoparsec.Text import decimal  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Text import char  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Text import sepBy  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Text import endOfLine  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Text import string  #41 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U3c_U3f_U3e  #41 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #49 (line in Coconut source)
from prelude.Data.ByteString.Builder import string7  #49 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import ParseError  #50 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import Position  #50 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import PositionRange  #50 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import conduitParser  #50 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import conduitParserEither  #50 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import sinkParser  #50 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import sinkParserEither  #50 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #59 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #60 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #60 (line in Coconut source)
from prelude.tests.helpers import raised  #61 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString.Char8 as A8  #62 (line in Coconut source)
import prelude.Data.Conduit.Combinators as C  #63 (line in Coconut source)
import prelude.Data.Conduit.List as CL  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def out(p: T.Any, xs: T.Any=()) -> list:  #67 (line in Coconut source)
    """What a conduit yields, given xs."""  #68 (line in Coconut source)
    return _coconut_tail_call_of(runConduitPure)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany(xs), p), sinkList))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(out)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def res(p: T.Any, xs: T.Any=()) -> T.Any:  #72 (line in Coconut source)
    """The result of a sink, given xs, and what it leaves."""  #73 (line in Coconut source)
    return _coconut_tail_call_of(runConduitPure)((_coconut_op_U2e_U7c)(  #74 (line in Coconut source)
        yieldMany(xs), p.__bind__(lambda x: sinkList.__fmap__(lambda rest: (x, rest)))))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(res)  #72 (line in Coconut source)


def logging() -> T.Any:  #79 (line in Coconut source)
    log: T.List[T.Any] = []  #80 (line in Coconut source)
    return log, lambda x: IO(lambda: log.append(x))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logging)  #79 (line in Coconut source)


@do  #84 (line in Coconut source)
@_coconut_lazy_annotated  #85 (line in Coconut source)
async def pairs() -> Conduit[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]:  #85 (line in Coconut source)
    x = await await_  #86 (line in Coconut source)
    y = await await_  #87 (line in Coconut source)
    _coconut_case_match_to_0 = (x, y)  #88 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #89 (line in Coconut source)
        _coconut_match_set_name_a = _coconut.unmatched  #89 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #89 (line in Coconut source)
        a = _coconut.unmatched  #89 (line in Coconut source)
        b = _coconut.unmatched  #89 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #89 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #89 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #89 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #89 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #89 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_2[0]  #89 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_3[0]  #89 (line in Coconut source)
                _coconut_case_match_check_0 = True  #89 (line in Coconut source)
    if _coconut_case_match_check_0:  #89 (line in Coconut source)
        a = _coconut_match_set_name_a  #89 (line in Coconut source)
        b = _coconut_match_set_name_b  #89 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #89 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(a), Just(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
        await yield_((a, b))  #90 (line in Coconut source)
        return pairs()  #91 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #92 (line in Coconut source)
        return pure(())  #93 (line in Coconut source)



def test_fusing() -> None:  #96 (line in Coconut source)
    assert (  #97 (line in Coconut source)
        out((_coconut_op_U2e_U7c)(pairs(), takeC(2)), count()) == [(0, 1), (2, 3)]  #98 (line in Coconut source)
        and out(pairs(), "abc") == [("a", "b"),])  #99 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3]), mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))), sumC)) == 12  #101 (line in Coconut source)
    assert (  #102 (line in Coconut source)
        runConduitPure((_coconut_op_U3d_U24_U3d)(yieldMany([1, 2]), sinkList))  #103 (line in Coconut source)
        == [1, 2]  #104 (line in Coconut source)
        == runConduitPure(fuse(yieldMany([1, 2]), sinkList)))  #105 (line in Coconut source)
    assert (  #107 (line in Coconut source)
        connect(yieldMany([1, 2]), sinkList) == pure([1, 2])  #108 (line in Coconut source)
        and unIO((_coconut_op_U24_U24)(yieldMany([1,]), ((_coconut_op_U2e_U7c)(iterMC(lambda _: IO(lambda: None)), sumC)))) == 1)  #109 (line in Coconut source)
    # fusing is associative, and nothing awaits from a source that has ended again
    assert out((_coconut_op_U2e_U7c)(((_coconut_op_U2e_U7c)(mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))), filterC((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())))), [1, 2, 3]) == [6, 8] == out((_coconut_op_U2e_U7c)(  #112 (line in Coconut source)
        mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), ((_coconut_op_U2e_U7c)(mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), filterC((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())))))), [1, 2, 3])  #113 (line in Coconut source)
    assert (  #115 (line in Coconut source)
        runConduitPure((_coconut_op_U2a_U3e)(await_, await_))  #116 (line in Coconut source)
        == nothing  #117 (line in Coconut source)
        == runConduitPure((_coconut_op_U2e_U7c)(yieldMany([]), ((_coconut_op_U2a_U3e)(await_, await_)))))  #118 (line in Coconut source)
    assert (isinstance)(raised(lambda: runConduitPure(yield_(1))), TypeError)  #120 (line in Coconut source)
    # (an iterator is kept for the next run)
    letters = yieldMany(iter("ab"))  #122 (line in Coconut source)
    assert [runConduitPure((_coconut_op_U2e_U7c)(letters, sinkList)) for _ in range(2)] == [["a", "b"],] * 2  #123 (line in Coconut source)
    assert (isinstance)(raised(lambda: runConduitPure(T.cast(T.Any, 1))), TypeError)  #124 (line in Coconut source)
    assert (  #125 (line in Coconut source)
        out((_coconut_op_U2a_U3e)(yield_(1), yield_(2))) == [1, 2]  #126 (line in Coconut source)
        and out(mconcat([yield_(1), yield_(2)])) == [1, 2])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fusing)  #96 (line in Coconut source)


def test_stack_safety() -> None:  #131 (line in Coconut source)
    assert (  #132 (line in Coconut source)
        runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(  #133 (line in Coconut source)
            yieldMany(range(20000)), mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), filterC(even)), lengthC))  #134 (line in Coconut source)
        == 10000)  #136 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)(replicateMC(20000, IO(lambda: 1)), sumC))) == 20000  #138 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        runConduitPure((_coconut_op_U2a_U3e)((_coconut_op_U2e_U7c)(yieldMany(range(20000)), peekForever(dropC(1))), nullC)) is True)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stack_safety)  #131 (line in Coconut source)


def test_effects_are_in_order() -> None:  #144 (line in Coconut source)
    log, say = logging()  #145 (line in Coconut source)
    source = (T.cast(T.Any, seqM))(mconcat([(_coconut_op_U2a_U3e)(liftIO(say(f"made {n}")), yield_(n)) for n in range(3)]), liftIO(  #146 (line in Coconut source)
        say("end")))  #147 (line in Coconut source)
    unIO(  #149 (line in Coconut source)
        runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(  #150 (line in Coconut source)
            source,  #151 (line in Coconut source)
            iterMC(lambda x: say(f"passed {x}"))),  #152 (line in Coconut source)
            takeC(2)),  #153 (line in Coconut source)
            mapM_C(lambda x: say(f"got {x}")))))  #154 (line in Coconut source)
    # (the third one isn't needed)
    assert log == ["made 0", "passed 0", "got 0", "made 1", "passed 1", "got 1"]  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects_are_in_order)  #144 (line in Coconut source)


def test_leftovers() -> None:  #161 (line in Coconut source)
    assert res((_coconut_op_U2a_U3e)(leftover(0), await_), [1,]) == (Just(0), [1,])  #162 (line in Coconut source)
    assert res((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(await_, leftover(5)), leftover(4)), [1, 2]) == ((), [4, 5, 2])  #163 (line in Coconut source)
    # they're only for the next conduit in line
    assert (  #165 (line in Coconut source)
        runConduitPure((_coconut_op_U2e_U7c)(  #166 (line in Coconut source)
            yieldMany([1, 2]), ((_coconut_op_U2a_U3e)(((_coconut_op_U2e_U7c)(  #167 (line in Coconut source)
            yieldMany([3, 4]), ((_coconut_op_U2a_U3e)(await_, leftover(9))))), sinkList))))  #168 (line in Coconut source)
        == [1, 2])  #170 (line in Coconut source)
    assert (  #172 (line in Coconut source)
        runConduitPure(  #173 (line in Coconut source)
            fuseReturnLeftovers(yieldMany([1, 2]), (_coconut_op_U2a_U3e)(leftover("b"), leftover("a"))))  #174 (line in Coconut source)
        == ((), ["a", "b"]))  #176 (line in Coconut source)
    back = fuseLeftovers(_coconut_partial(fmap, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))), mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (_coconut_op_U2a_U3e)(leftover(8), leftover(7)))  #178 (line in Coconut source)
    assert res(back, [1,]) == ((), [6, 7, 1])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_leftovers)  #161 (line in Coconut source)


def test_fusing_both() -> None:  #182 (line in Coconut source)
    log, say = logging()  #183 (line in Coconut source)
    counted = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(yieldMany([1, 2, 3]), liftIO(say("end"))), pure("done"))  #184 (line in Coconut source)
    assert unIO(runConduit(fuseBoth(counted, headC))) == ("done", Just(1)) and log == [  #185 (line in Coconut source)
        "end",]  #186 (line in Coconut source)
    assert (  #188 (line in Coconut source)
        unIO(runConduit(fuseBothMaybe(counted, headC))) == (nothing, Just(1))  #189 (line in Coconut source)
        and log == ["end",])  #190 (line in Coconut source)
    assert unIO(runConduit(fuseBothMaybe(counted, sumC))) == (Just("done"), 6)  #192 (line in Coconut source)
    assert unIO(runConduit(fuseUpstream(counted, sinkNull))) == "done"  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fusing_both)  #182 (line in Coconut source)


def test_resuming() -> None:  #196 (line in Coconut source)
    @do  #197 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #198 (line in Coconut source)
    async def body() -> IO[T.Any]:  #198 (line in Coconut source)
        rest, x = await ((_coconut_op_U24_U24_U2b)(yieldMany([1, 2, 3, 4, 5, 6]), CL.take(2)))  #199 (line in Coconut source)
        # what a sink puts back is still there
        rest2, y = await ((_coconut_op_U24_U24_U2b_U2b)(  #201 (line in Coconut source)
            rest, ((bind)(await_, (lambda x: (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(leftover(x.x), leftover(0)), pure(x)))))))  #202 (line in Coconut source)
        z = await ((_coconut_op_U24_U24_U2b_U2d)(rest2, CL.take(3)))  #204 (line in Coconut source)
        return pure((x, y, z))  #205 (line in Coconut source)


    assert unIO(body()) == ([1, 2], Just(3), [0, 3, 4])  #207 (line in Coconut source)
    rest: T.Any = (_coconut_op_U24_U3d_U2b)(sealConduitT(yieldMany([1, 2, 3])), mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))  #208 (line in Coconut source)
    first: T.Any = CL.uncons(rest)  #209 (line in Coconut source)
    assert first.x[0] == 2 and runConduitPure((_coconut_op_U2e_U7c)(unsealConduitT(rest), sinkList)) == [  #210 (line in Coconut source)
        2, 4, 6]  #211 (line in Coconut source)
    assert (  #213 (line in Coconut source)
        CL.unconsEither(sealConduitT((_coconut_op_U2a_U3e)(yield_(1), pure("x")))).x[0] == 1  #214 (line in Coconut source)
        and CL.unconsEither(sealConduitT(pure("x"))) == Left("x"))  #215 (line in Coconut source)
    assert CL.uncons(sealConduitT(pure(()))) == nothing  #217 (line in Coconut source)

    @do  #219 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ConduitT": lambda: not TYPE_CHECKING and ConduitT})  #220 (line in Coconut source)
    async def within() -> ConduitT:  #220 (line in Coconut source)
        rest, x = await ((_coconut_op_U3d_U24_U24_U2b)(mapC((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), headC))  #221 (line in Coconut source)
        rest2, y = await ((_coconut_op_U3d_U24_U24_U2b_U2b)(rest, headC))  #222 (line in Coconut source)
        return pure((x, y)) if False else ((_coconut_op_U3d_U24_U24_U2b_U2d)(rest2, sinkList)).__fmap__(lambda z: (x, y, z))  #223 (line in Coconut source)


    assert runConduitPure((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3, 4]), within())) == (  #225 (line in Coconut source)
        Just(2), Just(4), [6, 8])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resuming)  #196 (line in Coconut source)


def test_zipping() -> None:  #230 (line in Coconut source)
    assert out(zipSources(yieldMany("abc"), yieldMany(count()))) == [  #231 (line in Coconut source)
        ("a", 0), ("b", 1), ("c", 2)]  #232 (line in Coconut source)
    assert out(sequenceSources([yieldMany("ab"), yieldMany("cde")])) == [  #234 (line in Coconut source)
        ["a", "c"], ["b", "d"]]  #235 (line in Coconut source)
    assert res(zipSinks(sumC, lengthC), [1, 2, 3]) == ((6, 3), [])  #237 (line in Coconut source)
    # each keeps what it puts back for itself
    assert (  #239 (line in Coconut source)
        res(  #240 (line in Coconut source)
            sequenceSinks([(_coconut_op_U2e_U7c)(takeC(1), sinkList), ((_coconut_op_U2a_U3e)(peekC, headC)).__fmap__(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x"))), sumC]),  #241 (line in Coconut source)
            [4, 5]) == ([[4,]  #242 (line in Coconut source)
        , 4, 9], []))  #244 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_lambda_0 = (lambda total: (lambda n: total / n))  #246 (line in Coconut source)
    else:  #246 (line in Coconut source)
        def _coconut_lambda_0(total):  #246 (line in Coconut source)
            return lambda n: total / n  #246 (line in Coconut source)

    average = (_coconut_op_U3c_U2a_U3e)(ZipSink(sumC).__fmap__(((lambda total: (lambda n: total / n)) if TYPE_CHECKING else _coconut_lambda_0)), ZipSink(  #246 (line in Coconut source)
        lengthC))  #247 (line in Coconut source)
    assert res(average.getZipSink, [1, 2, 3, 6])[0] == 3  #249 (line in Coconut source)
    both = (_coconut_op_U3c_U2a_U3e)(ZipConduit(mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__fmap__(const)), ZipConduit(  #250 (line in Coconut source)
        concatMapC(lambda x: [x, x])))  #251 (line in Coconut source)
    assert out(both.getZipConduit, [1, 2, 3]) == [2, 1, 1, 3, 2, 2, 4, 3, 3]  #253 (line in Coconut source)
    assert (  #254 (line in Coconut source)
        out(sequenceConduits({"a": mapC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), "b": pure(5)}).__fmap__(const(())), [1,]) == [2,])  #255 (line in Coconut source)
    assert out(mergeSource(yieldMany(count())), "ab") == [(0, "a"), (1, "b")]  #258 (line in Coconut source)
    assert out((_coconut_op_U2a_U3e)(mergeSource(yieldMany([1,])), mapC(lambda x: x)), "ab") == [(1, "a"), "b"]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zipping)  #230 (line in Coconut source)


def test_passthrough() -> None:  #262 (line in Coconut source)
    log, say = logging()  #263 (line in Coconut source)
    p = passthroughSink(CL.take(2), say)  #264 (line in Coconut source)
    assert (  #265 (line in Coconut source)
        unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3]), p), sinkList))) == [1, 2, 3]  #266 (line in Coconut source)
        and log == [[1, 2],])  #267 (line in Coconut source)
    assert (  #269 (line in Coconut source)
        unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3]), passthroughSink(sumC, say)), sinkList)))  #270 (line in Coconut source)
        == [1, 2, 3]  #271 (line in Coconut source)
        and log[-1] == 6)  #272 (line in Coconut source)
    # the sink gets as much as whatever is downstream
    assert (  #275 (line in Coconut source)
        unIO(  #276 (line in Coconut source)
            runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(  #277 (line in Coconut source)
                yieldMany([1, 2, 3]), passthroughSink(CL.take(1), say)), CL.take(1)))) == [1,])  #278 (line in Coconut source)
    assert (  #283 (line in Coconut source)
        unIO(sourceToList((_coconut_op_U2a_U3e)(yieldMany([1, 2]), liftIO(say("x"))))) == [1, 2]  #284 (line in Coconut source)
        and log[-1] == "x")  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_passthrough)  #262 (line in Coconut source)


def test_mapping() -> None:  #289 (line in Coconut source)
    assert out(mapOutput((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), yieldMany([1, 2]))) == [2, 3]  #290 (line in Coconut source)
    assert (  #291 (line in Coconut source)
        out(mapOutputMaybe(lambda x: Just(x + 1) if x > 1 else nothing, yieldMany([1, 2])))  #292 (line in Coconut source)
        == [3,])  #293 (line in Coconut source)
    peeking = (bind)(peekC, (lambda x: headC.__fmap__(lambda y: (x, y))))  #295 (line in Coconut source)
    assert res(mapInput(str, _coconut_base_compose(int, (Just, 0, False)), peeking), [1, 2]) == (  #296 (line in Coconut source)
        (Just("1"), Just("1")), [2,])  #297 (line in Coconut source)
    assert (  #299 (line in Coconut source)
        res(  #300 (line in Coconut source)
            mapInputM(_coconut_base_compose(str, (pure, 0, False)), _coconut_base_compose(int, (Just, 0, False), (pure, 0, False)), (_coconut_op_U3c_U2a)(headC, leftover("7"))),  #301 (line in Coconut source)
            [1, 2])  #302 (line in Coconut source)
        == (Just("1"), [7, 2]))  #304 (line in Coconut source)
    # (transPipe starts the state again for each part of the conduit)
    counting = awaitForever(lambda x: (bind)(lift((_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), get)), (lambda n: yield_((n, x)))))  #307 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany("ab"), transPipe(_coconut_complex_partial(evalStateT, {1: 0}, 2, ()), counting)), sinkList)) == [  #308 (line in Coconut source)
        (1, "a"), (1, "b")]  #309 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany("ab"), evalStateC(0, counting)), sinkList)) == [  #311 (line in Coconut source)
        (1, "a"), (2, "b")]  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapping)  #289 (line in Coconut source)


def test_exceptions() -> None:  #316 (line in Coconut source)
    failing = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(yield_(1), liftIO(throwIO(ValueError("oh no")))), yield_(2))  #317 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)(catchC(failing, lambda e: yield_(str(e))), sinkList))) == [  #318 (line in Coconut source)
        1, "oh no"]  #319 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    def _coconut_lambda_1(e: KeyError):  #321 (line in Coconut source)
        return _coconut_tail_call_of(yield_)("no")  #321 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"KeyError": lambda: KeyError})  #321 (line in Coconut source)



    handler = _coconut_lambda_1  #321 (line in Coconut source)
    assert (  #322 (line in Coconut source)
        (isinstance)(  #324 (line in Coconut source)
        raised(lambda: unIO(runConduit((_coconut_op_U2e_U7c)(handleC(handler, failing), sinkList)))),  #323 (line in Coconut source)
        ValueError))  #324 (line in Coconut source)
    result: T.Any = unIO(runConduit(fuseUpstream(tryC(failing), sinkNull)))  #326 (line in Coconut source)
    assert (isinstance)(result, Left) and str(result.x) == "oh no"  #327 (line in Coconut source)
    assert unIO(runConduit(tryC(pure(3)))) == Right(3)  #328 (line in Coconut source)
    # an exception from downstream isn't its business
    downstream = (_coconut_op_U2e_U7c)(catchC(yield_(1), lambda _: yield_(2)), mapM_C(  #330 (line in Coconut source)
        lambda _: throwIO(ValueError("later"))))  #331 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runConduit(downstream))), ValueError)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #316 (line in Coconut source)


def test_brackets() -> None:  #336 (line in Coconut source)
    log, say = logging()  #337 (line in Coconut source)
    source = ((_coconut_op_U2a_U3e)(  #338 (line in Coconut source)
        bracketP((_coconut_op_U2a_U3e)(  #339 (line in Coconut source)
            say("open"), pure(3)), lambda n: say(f"close {n}"), lambda n: yieldMany(range(n))),  #340 (line in Coconut source)
        liftIO(say("after"))))  #342 (line in Coconut source)
    assert unIO(runConduitRes((_coconut_op_U2e_U7c)(source, sinkList))) == [0, 1, 2] and log == [  #344 (line in Coconut source)
        "open", "close 3", "after"]  #345 (line in Coconut source)
    # it's closed at the end if it's not needed anymore
    assert unIO(runConduitRes((_coconut_op_U3c_U2a)(((_coconut_op_U2e_U7c)(source, headC)), liftIO(say("done"))))) == Just(0)  #348 (line in Coconut source)
    assert log[3:] == ["open", "done", "close 3"]  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_brackets)  #336 (line in Coconut source)


def test_transformers() -> None:  #352 (line in Coconut source)
    @do  #353 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Conduit": lambda: not TYPE_CHECKING and Conduit, "T": lambda: not TYPE_CHECKING and T})  #354 (line in Coconut source)
    async def body() -> Conduit[T.Any, T.Any]:  #354 (line in Coconut source)
        s = await get  #355 (line in Coconut source)
        await put(s + 1)  #356 (line in Coconut source)
        return yield_(s)  #357 (line in Coconut source)


    assert runConduitPure(fuseBoth(runStateC(5, (_coconut_op_U2a_U3e)(body(), body())), sinkList)) == (  #359 (line in Coconut source)
        ((), 7), [5, 6])  #360 (line in Coconut source)
    assert runConduitPure(fuseBoth(execStateC(5, body()), sinkNull))[0] == 6  #362 (line in Coconut source)
    into = stateC(lambda s: (_coconut_op_U2a_U3e)(yield_(s), pure(("r", s + 1))))  #363 (line in Coconut source)
    assert unIO(runStateT(runConduit(fuseUpstream(into, sinkNull)), 1)) == ("r", 2)  #364 (line in Coconut source)
    assert (  #365 (line in Coconut source)
        out(runReaderC(3, (bind)(lift(ask), yield_))) == [3,]  #366 (line in Coconut source)
        and out(runReaderC(3, readerC(yield_))) == [3,])  #367 (line in Coconut source)
    told = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(tell(["a",]), yield_(1)), tell(["b",]))  #369 (line in Coconut source)
    assert runConduitPure(fuseBoth(runWriterC(told), sinkList)) == (  #370 (line in Coconut source)
        ((), ["a", "b"]), [1,])  #371 (line in Coconut source)
    assert (  #373 (line in Coconut source)
        runConduitPure(fuseUpstream(execWriterC(writerC(pure((1, "w")))), sinkNull))  #374 (line in Coconut source)
        == "w")  #375 (line in Coconut source)
    bad = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(yield_(1), lift(throwError("no"))), yield_(2))  #377 (line in Coconut source)
    assert runConduitPure(fuseBoth(runExceptC(bad), sinkList)) == (Left("no"), [1,])  #378 (line in Coconut source)
    assert runConduitPure(fuseBoth(runExceptC(catchExceptC(bad, yield_)), sinkList)) == (  #379 (line in Coconut source)
        Right(()), [1, "no"])  #380 (line in Coconut source)
    assert runExceptT(runConduit(exceptC(pure(Left("e"))))) == pure(Left("e"))  #382 (line in Coconut source)
    assert runConduitPure(runMaybeC(maybeC(pure(nothing)))) == nothing and runConduitPure(runMaybeC(pure(1))) == Just(  #383 (line in Coconut source)
        1)  #384 (line in Coconut source)
    rws = rwsC(lambda r, s: (_coconut_op_U2a_U3e)(yield_(r), pure((s, s + 1, "w"))))  #386 (line in Coconut source)
    assert runConduitPure(fuseBoth(runRWSC(1, 2, rws), sinkList)) == ((2, 3, "w"), [1,])  #387 (line in Coconut source)
    assert runConduitPure(fuseUpstream(evalRWSC(1, 2, rws), sinkNull)) == (2, "w")  #388 (line in Coconut source)
    assert runConduitPure(fuseUpstream(execRWSC(1, 2, rws), sinkNull)) == (3, "w")  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformers)  #352 (line in Coconut source)


def test_sources() -> None:  #392 (line in Coconut source)
    assert out(unfoldC(lambda n: Just((n, n - 1)) if n else nothing, 3)) == [3, 2, 1]  #393 (line in Coconut source)
    assert out(enumFromToC(1, 3)) == [1, 2, 3] == out((_coconut_op_U2e_U7c)(iterateC((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1), takeC(3))) and out(replicateC(2, "a")) == [  #394 (line in Coconut source)
        "a", "a"]  #395 (line in Coconut source)
    assert out((_coconut_op_U2e_U7c)(repeatC(1), takeC(2))) == [1, 1] and out(yieldM(pure(1))) == [1,]  #397 (line in Coconut source)
    numbers = iter(range(9))  #398 (line in Coconut source)
    assert (  #399 (line in Coconut source)
        unIO(runConduit((_coconut_op_U2e_U7c)(repeatWhileMC(IO(lambda: next(numbers)), (_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), sinkList)))  #400 (line in Coconut source)
        == [0, 1, 2]  #401 (line in Coconut source)
        and next(numbers) == 4)  #402 (line in Coconut source)
    assert (  #404 (line in Coconut source)
        unIO(runConduit((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(repeatMC(IO(lambda: next(numbers))), takeC(2)), sinkList)))  #405 (line in Coconut source)
        == [5, 6])  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sources)  #392 (line in Coconut source)


def test_folds() -> None:  #410 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    def _coconut_lambda_2(x: int, s: int):  #411 (line in Coconut source)
        if x < 3:  #411 (line in Coconut source)
            return _coconut_tail_call_of(Right)(s + x)  #411 (line in Coconut source)
        return _coconut_tail_call_of(Left)(s)  #411 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #411 (line in Coconut source)



    small = _coconut_lambda_2  #411 (line in Coconut source)
    assert (  #412 (line in Coconut source)
        res(foldlC((_coconut_minus), 10), [1, 2]) == (7, [])  #413 (line in Coconut source)
        and res(foldlCE((_coconut_minus), 10), [[1,], [2, 3]]) == (4, []))  #414 (line in Coconut source)
    assert (  #416 (line in Coconut source)
        res(foldC, ["a", "b"])[0] == "ab"  #417 (line in Coconut source)
        and res(foldCE, [["a", "b"], ["c",]])[0] == "abc"  #418 (line in Coconut source)
        and res(C.foldl1(max), [1, 3, 2])[0] == Just(3))  #419 (line in Coconut source)
    assert (  #421 (line in Coconut source)
        res(foldMapC(str), [1, 2])[0]  #422 (line in Coconut source)
        == "12"  #423 (line in Coconut source)
        == res(foldMapCE(str), [[1,], [2,]])[0]  #424 (line in Coconut source)
        == res(foldMapMC(_coconut_base_compose(str, (pure, 0, False))), [1, 2])[0])  #425 (line in Coconut source)
    assert (  #427 (line in Coconut source)
        res(foldMC(lambda acc, x: pure(acc + x), 0), [1, 2])[0]  #428 (line in Coconut source)
        == 3  #429 (line in Coconut source)
        == res(foldMCE(lambda acc, x: pure(acc + x), 0), [[1, 2],])[0])  #430 (line in Coconut source)
    assert res(C.foldWhile(small, 0), [1, 2, 3, 4]) == (Left(3), [4,])  #432 (line in Coconut source)
    chunks = [[1, 2], [], [3,]]  #433 (line in Coconut source)
    assert [res(p, [2, 3, 1])[0] for p in (sumC, productC, lengthC, maximumC, minimumC, lastC)] == [  #434 (line in Coconut source)
        6, 6, 3, Just(3), Just(1), Just(1)]  #435 (line in Coconut source)
    assert [res(p, chunks)[0] for p in (sumCE, productCE, lengthCE, maximumCE, minimumCE, lastCE)] == [  #437 (line in Coconut source)
        6, 6, 3, Just(3), Just(1), Just(3)]  #438 (line in Coconut source)
    assert [res(p)[0] for p in (sumC, productC, lengthC, maximumC, minimumC, lastC)] == [  #440 (line in Coconut source)
        0, 1, 0, nothing, nothing, nothing]  #441 (line in Coconut source)
    assert (  #443 (line in Coconut source)
        res(lengthIfC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3])[0] == 2 == res(lengthIfCE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), chunks)[0]  #444 (line in Coconut source)
        and res(lastDefC(0))[0] == 0)  #445 (line in Coconut source)
    assert res(asumC, [nothing, Just(1), Just(2)])[0] == Just(1)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #410 (line in Coconut source)


def test_searches() -> None:  #450 (line in Coconut source)
    assert res(findC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3]) == (Just(2), [3,]) and res(findC((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ()))), [1,]) == (  #451 (line in Coconut source)
        nothing, [])  #452 (line in Coconut source)
    assert (  #454 (line in Coconut source)
        res(anyC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3]) == (True, [3,])  #455 (line in Coconut source)
        and res(allC((_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ()))), [1, 2, 3]) == (False, [3,]))  #456 (line in Coconut source)
    assert res(allCE((_coconut_complex_partial(_coconut.operator.lt, {1: 4}, 2, ()))), [[1,], [2, 3]])[0] and not res(anyCE((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ()))), [[1,], [2, 3]])[  #458 (line in Coconut source)
        0]  #459 (line in Coconut source)
    assert ((  #461 (line in Coconut source)
            res(andC, [True, False])[0],  #463 (line in Coconut source)
            res(orC, [True, False])[0],  #464 (line in Coconut source)
            res(andCE, [[True,],])[0],  #465 (line in Coconut source)
            res(orCE, [[False,],])[0])  #466 (line in Coconut source)
        == (False, True, True, False))  #468 (line in Coconut source)
    assert (res(elemC(1), [1, 2])[0], res(notElemC(1), [1, 2])[0]) == (True, False)  #470 (line in Coconut source)
    assert (res(elemCE("a"), ["ba", "c"]), res(notElemCE("a"), ["c",])[0]) == (  #471 (line in Coconut source)
        (True, ["c",]), True)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_searches)  #450 (line in Coconut source)


def test_heads() -> None:  #476 (line in Coconut source)
    assert (  #477 (line in Coconut source)
        res(headC, [1, 2]) == (Just(1), [2,])  #478 (line in Coconut source)
        and res(headC) == (nothing, [])  #479 (line in Coconut source)
        and res(headDefC(5)) == (5, []))  #480 (line in Coconut source)
    assert (  #482 (line in Coconut source)
        res(headCE, ["", "ab", "c"]) == (Just("a"), ["b", "c"])  #483 (line in Coconut source)
        and res(headCE, ["a",]) == (Just("a"), []))  #484 (line in Coconut source)
    assert (  #486 (line in Coconut source)
        res(peekC, [1, 2]) == (Just(1), [1, 2])  #487 (line in Coconut source)
        and res(peekC) == (nothing, [])  #488 (line in Coconut source)
        and res(peekCE, ["", "ab"]) == (Just("a"), ["ab",]))  #489 (line in Coconut source)
    assert (  #491 (line in Coconut source)
        res(nullC, [1,]) == (False, [1,])  #492 (line in Coconut source)
        and res(nullC) == (True, [])  #493 (line in Coconut source)
        and res(nullCE, ["", "a"]) == (False, ["a",])  #494 (line in Coconut source)
        and res(nullCE, ["",])[0])  #495 (line in Coconut source)
    assert res(awaitNonNull, ["", "a"]) == (Just("a"), [])  #497 (line in Coconut source)
    assert (  #498 (line in Coconut source)
        res(dropC(2), [1, 2, 3]) == ((), [3,])  #499 (line in Coconut source)
        and res(dropCE(3), ["ab", "cd", "e"]) == ((), ["d", "e"]))  #500 (line in Coconut source)
    assert res(dropWhileC((_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ()))), [1, 2, 1]) == ((), [2, 1]) and res(dropWhileCE((_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), ["aa", "ab", "c"]) == (  #502 (line in Coconut source)
        (), ["b", "c"])  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heads)  #476 (line in Coconut source)


def test_taking() -> None:  #507 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(takeC(2), headC), [1, 2, 3]) == (Just(1), [2, 3]) and res(takeExactlyC(2, headC), [1, 2, 3]) == (  #508 (line in Coconut source)
        Just(1), [3,])  #509 (line in Coconut source)
    assert out(takeCE(3), ["ab", "cd"]) == ["ab", "c"] and res((_coconut_op_U2e_U7c)(takeCE(3), sinkList), ["ab", "cd"]) == (  #511 (line in Coconut source)
        ["ab", "c"], ["d",])  #512 (line in Coconut source)
    assert res(takeExactlyCE(3, headCE), ["ab", "cd"]) == (Just("a"), ["d",])  #514 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(takeWhileC((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), sinkList), [1, 2, 3, 1]) == ([1, 2], [3, 1])  #515 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(takeWhileCE((_coconut_complex_partial(_coconut.operator.ne, {1: "b"}, 2, ()))), sinkList), ["aa", "ab", "c"]) == (  #516 (line in Coconut source)
        ["aa", "a"], ["b", "c"])  #517 (line in Coconut source)
    assert (  #519 (line in Coconut source)
        res((_coconut_op_U2e_U7c)(mapWhileC(lambda x: Just(x + 1) if x < 3 else nothing), sinkList), [1, 2, 3])  #520 (line in Coconut source)
        == ([2, 3], [3,]))  #521 (line in Coconut source)
    assert res(lineC(sinkLazy), ["ab", "c\nd", "e"]) == ("abc", ["d", "e"]) and res(lineC(headCE), ["ab", "c\n"]) == (  #523 (line in Coconut source)
        Just("a"), [])  #524 (line in Coconut source)
    assert res(lineAsciiC(sinkLazy), [b"ab\ncd",]) == (b"ab", [b"cd",])  #526 (line in Coconut source)
    assert out(peekForever((bind)(CL.take(2), yield_)), [1, 2, 3]) == [[1, 2], [3,]]  #527 (line in Coconut source)
    assert out(peekForeverE((bind)(lineC(sinkLazy), yield_)), ["a\nb", "", "c\n", ""]) == [  #528 (line in Coconut source)
        "a", "bc"]  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking)  #507 (line in Coconut source)


def test_elements() -> None:  #533 (line in Coconut source)
    assert (  #534 (line in Coconut source)
        out(mapCE((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [[1, 2], [3,]]) == [[2, 3], [4,]]  #535 (line in Coconut source)
        and out(omapCE(str.upper), ["ab",]) == ["AB",])  #536 (line in Coconut source)
    assert (  #538 (line in Coconut source)
        out(concatC, ["ab", "c"]) == ["a", "b", "c"]  #539 (line in Coconut source)
        and out(concatMapC(range), [2, 3]) == [0, 1, 0, 1, 2])  #540 (line in Coconut source)
    assert out(concatMapCE((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), ["ab",]) == ["aabb",]  #542 (line in Coconut source)
    assert (  #543 (line in Coconut source)
        out(filterC((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3]  #544 (line in Coconut source)
        and out(filterCE((_coconut_complex_partial(_coconut.operator.ne, {1: "a"}, 2, ()))), ["abc", "a"]) == ["bc", ""])  #545 (line in Coconut source)
    assert (  #547 (line in Coconut source)
        out(filterCE((_coconut_complex_partial(_coconut.operator.gt, {1: 97}, 2, ()))), [b"abc",]) == [b"bc",]  #548 (line in Coconut source)
        and out(filterCE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), [[1, 2],]) == [[2,],])  #549 (line in Coconut source)
    keep = _coconut_base_compose((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (pure, 0, False))  #551 (line in Coconut source)
    assert (  #552 (line in Coconut source)
        out(filterMC(keep), [1, 2]) == [2,]  #553 (line in Coconut source)
        and out(filterMCE(keep), [[1, 2, 3],]) == [[2, 3],]  #554 (line in Coconut source)
        and out(filterMCE(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.gt, {1: 97}, 2, ())), (pure, 0, False))), [b"ab",]) == [b"b",])  #555 (line in Coconut source)
    assert (  #557 (line in Coconut source)
        out(mapMC(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (pure, 0, False))), [1,]) == [2,]  #558 (line in Coconut source)
        and out(mapMCE(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (pure, 0, False))), [[1, 2],]) == [[2, 3],])  #559 (line in Coconut source)
    assert out(concatMapMC(_coconut_base_compose(range, (pure, 0, False))), [2,]) == [0, 1]  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_elements)  #533 (line in Coconut source)


def test_states() -> None:  #564 (line in Coconut source)
    assert (  #565 (line in Coconut source)
        out(scanlC((_coconut.operator.add), 0), [1, 2, 3]) == [0, 1, 3, 6] == out(  #566 (line in Coconut source)
            scanlMC(lambda x, y: pure(x + y), 0), [1, 2, 3])  #567 (line in Coconut source)
        and out(scanlC((_coconut.operator.add), 0)) == [0,])  #569 (line in Coconut source)
    step = lambda x, s: Right((s + x, x * 2)) if x < 3 else Left(100)  #571 (line in Coconut source)
    assert (  #572 (line in Coconut source)
        runConduitPure(  #573 (line in Coconut source)
            fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2, 3, 4]), mapAccumWhileC(step, 0)), sinkList))  #574 (line in Coconut source)
        == (100, [2, 4]))  #576 (line in Coconut source)
    assert runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), mapAccumWhileMC(lambda x, s: pure(step(x, s)), 0)), sinkList)) == (  #578 (line in Coconut source)
        3, [2, 4])  #579 (line in Coconut source)
    assert out(concatMapAccumC(lambda x, s: (s + x, [s, x]), 0), [1, 2]) == [0, 1, 1, 2]  #581 (line in Coconut source)
    assert (  #582 (line in Coconut source)
        out(intersperseC(0), [1, 2, 3]) == [1, 0, 2, 0, 3] and out(intersperseC(0)) == [])  #583 (line in Coconut source)
    assert out(slidingWindowC(2), [1, 2, 3, 4]) == [[1, 2], [2, 3], [3, 4]] and out(slidingWindowC(5), [1, 2]) == [  #585 (line in Coconut source)
        [1, 2],]  #586 (line in Coconut source)
    assert (  #588 (line in Coconut source)
        res(  #589 (line in Coconut source)
            mapAccumS(  #590 (line in Coconut source)
                lambda a, s: ((_coconut_op_U2e_U7c)(mapC((_coconut_complex_partial(_coconut.operator.mul, {1: a}, 2, ()))), CL.take(a))).__fmap__(lambda xs: s + xs), [],  #591 (line in Coconut source)
                yieldMany(count(1))),  #593 (line in Coconut source)
            range(4)  #595 (line in Coconut source)
        )[0]  #596 (line in Coconut source)
        == [1, 4, 6, 12, 15, 18])  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_states)  #564 (line in Coconut source)


def test_chunks() -> None:  #601 (line in Coconut source)
    assert (  #602 (line in Coconut source)
        out(conduitVector(2), [1, 2, 3]) == [(1, 2), (3,)]  #603 (line in Coconut source)
        and res(sinkVectorN(2), [1, 2, 3]) == ((1, 2), [3,])  #604 (line in Coconut source)
        and res(sinkVector, [1,])[0] == (1,))  #605 (line in Coconut source)
    assert out(chunksOfCE(2), ["abc", "", "de", "f", "g"]) == ["ab", "cd", "ef", "g"]  #607 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(chunksOfExactlyCE(2), sinkList), ["a", "bc"]) == (["ab",], ["c",])  #608 (line in Coconut source)
    assert out(linesUnboundedC, ["ab\nc", "d\n\ne"]) == ["ab", "cd", "", "e"] and out(linesUnboundedC, ["a\n",]) == [  #609 (line in Coconut source)
        "a",]  #610 (line in Coconut source)
    assert out(linesUnboundedAsciiC, [b"a\nb",]) == [b"a", b"b"]  #612 (line in Coconut source)
    assert (  #613 (line in Coconut source)
        out(unlinesC, ["a", "b"]) == ["a\n", "b\n"]  #614 (line in Coconut source)
        and out(unlinesAsciiC, [b"a",]) == [b"a\n",])  #615 (line in Coconut source)
    assert (  #617 (line in Coconut source)
        res(sinkLazy, ["a", "b"])[0] == "ab"  #618 (line in Coconut source)
        and res(sinkLazyBuilder, [string7("a"), string7("b")])[0] == b"ab")  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chunks)  #601 (line in Coconut source)


def test_text() -> None:  #623 (line in Coconut source)
    assert (  #624 (line in Coconut source)
        out(encodeUtf8C, ["é",]) == [b"\xc3\xa9",]  #625 (line in Coconut source)
        and out(decodeUtf8C, [b"a\xc3", b"\xa9b"]) == ["a", "éb"])  #626 (line in Coconut source)
    assert (  #628 (line in Coconut source)
        out(decodeUtf8C, [b"a\xc3",]) == ["a", "\ufffd"]  #629 (line in Coconut source)
        and (isinstance)(raised(lambda: out(decodeUtf8C, [b"\xff",])), UnicodeError))  #630 (line in Coconut source)
    assert out(decodeUtf8LenientC, [b"a\xff", b"b"]) == ["a\ufffd", "b"]  #632 (line in Coconut source)
    assert out(builderToByteString, [byteString(b"a"), byteString(b"")]) == [b"a",]  #633 (line in Coconut source)
    assert out(builderToByteStringFlush, [Chunk(byteString(b"a")), Flush_()]) == [  #634 (line in Coconut source)
        Chunk(b"a"), Flush_()]  #635 (line in Coconut source)
    assert (  #637 (line in Coconut source)
        show([Chunk(1), Flush_()]) == "[Chunk 1,Flush]"  #638 (line in Coconut source)
        and Chunk(1).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == Chunk(2))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #623 (line in Coconut source)


def test_files(tmp_path: T.Any, capsys: T.Any) -> None:  #643 (line in Coconut source)
    path = str(tmp_path / "a.txt")  #644 (line in Coconut source)
    copy = str(tmp_path / "b.txt")  #645 (line in Coconut source)
    data = b"line\n" * 20000  #646 (line in Coconut source)
    unIO(runConduitRes((_coconut_op_U2e_U7c)(yieldMany([data, b"end"]), sinkFile(path))))  #647 (line in Coconut source)
    unIO(runConduitRes((_coconut_op_U2e_U7c)(sourceFile(path), sinkFileCautious(copy))))  #648 (line in Coconut source)
    assert (  #649 (line in Coconut source)
        (tmp_path / "b.txt").read_bytes() == data + b"end"  #650 (line in Coconut source)
        and len(list(tmp_path.iterdir())) == 2)  #651 (line in Coconut source)
    assert (  #653 (line in Coconut source)
        unIO(  #654 (line in Coconut source)
            runConduitRes((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(sourceFile(path), decodeUtf8C), linesUnboundedC), lengthC)))  #655 (line in Coconut source)
        == 20001)  #657 (line in Coconut source)
    # a cautious one leaves the file alone if something fails
    failing = (_coconut_op_U2e_U7c)(((_coconut_op_U2a_U3e)(yield_(b"x"), liftIO(throwIO(ValueError("no"))))), sinkFileCautious(  #660 (line in Coconut source)
        copy))  #661 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runConduitRes(failing))), ValueError)  #663 (line in Coconut source)
    assert (  #664 (line in Coconut source)
        (tmp_path / "b.txt").read_bytes() == data + b"end"  #665 (line in Coconut source)
        and len(list(tmp_path.iterdir())) == 2)  #666 (line in Coconut source)
    assert (  #668 (line in Coconut source)
        unIO(withSourceFile(path, lambda source: runConduit((_coconut_op_U2e_U7c)(source, lengthCE))))  #669 (line in Coconut source)
        == len(data) + 3)  #670 (line in Coconut source)
    unIO(withSinkFile(path, lambda sink: runConduit((_coconut_op_U2e_U7c)(yield_(b"new"), sink))))  #672 (line in Coconut source)
    unIO(  #673 (line in Coconut source)
        withSinkFileBuilder(  #674 (line in Coconut source)
            copy, lambda sink: runConduit((_coconut_op_U2e_U7c)(yield_(byteString(b"built")), sink))))  #675 (line in Coconut source)
    assert ((tmp_path / "a.txt").read_bytes(), (tmp_path / "b.txt").read_bytes()) == (  #678 (line in Coconut source)
        b"new", b"built")  #679 (line in Coconut source)
    unIO(withSinkFileCautious(copy, lambda sink: runConduit((_coconut_op_U2e_U7c)(yield_(b"again"), sink))))  #681 (line in Coconut source)
    assert (tmp_path / "b.txt").read_bytes() == b"again"  #682 (line in Coconut source)

    @do  #684 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ResourceT": lambda: not TYPE_CHECKING and ResourceT})  #685 (line in Coconut source)
    async def temporary() -> ResourceT:  #685 (line in Coconut source)
        name = await runConduit((_coconut_op_U2e_U7c)(yield_(b"tmp"), sinkTempFile(str(tmp_path), "t.txt")))  #686 (line in Coconut source)
        return runConduit((_coconut_op_U2e_U7c)(sourceFile(name), sinkList)).__fmap__(lambda x: (name, x))  #687 (line in Coconut source)


    name, contents = unIO(runResourceT(temporary()))  #689 (line in Coconut source)
    assert (  #690 (line in Coconut source)
        contents == [b"tmp",]  #691 (line in Coconut source)
        and name.startswith(str(tmp_path))  #692 (line in Coconut source)
        and len(list(tmp_path.iterdir())) == 2)  #693 (line in Coconut source)
    (tmp_path / "d").mkdir()  #695 (line in Coconut source)
    (tmp_path / "d" / "c.txt").write_text("c")  #696 (line in Coconut source)
    assert sorted(unIO(runConduitRes((_coconut_op_U2e_U7c)(sourceDirectory(str(tmp_path)), sinkList)))) == sorted(  #697 (line in Coconut source)
        map(str, tmp_path.iterdir()))  #698 (line in Coconut source)
    deep = unIO(runConduitRes((_coconut_op_U2e_U7c)(sourceDirectoryDeep(False, str(tmp_path)), sinkList)))  #700 (line in Coconut source)
    assert sorted(deep) == [path, copy, str(tmp_path / "d" / "c.txt")]  #701 (line in Coconut source)
    unIO(runConduit((_coconut_op_U2e_U7c)(yieldMany([1, "a"]), printC)))  #702 (line in Coconut source)
    assert capsys.readouterr().out == '1\n"a"\n'  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #643 (line in Coconut source)


def test_list_module() -> None:  #706 (line in Coconut source)
    assert (  #707 (line in Coconut source)
        res(CL.take(2), [1, 2, 3]) == ([1, 2], [3,])  #708 (line in Coconut source)
        and res((_coconut_op_U2e_U7c)(CL.isolate(2), CL.consume), [1, 2, 3]) == ([1, 2], [3,]))  #709 (line in Coconut source)
    assert (  #711 (line in Coconut source)
        res(CL.fold((_coconut.operator.add), 0), [1, 2])[0] == 3  #712 (line in Coconut source)
        and out(CL.sourceNull) == []  #713 (line in Coconut source)
        and out(CL.sourceList([1,])) == [1,])  #714 (line in Coconut source)
    until = lambda n: Right((n, n + 1)) if n < 3 else Left("end")  #716 (line in Coconut source)
    assert runConduitPure(fuseBoth(CL.unfoldEither(until, 1), sinkList)) == (  #717 (line in Coconut source)
        "end", [1, 2])  #718 (line in Coconut source)
    assert runConduitPure(fuseBoth(CL.unfoldEitherM(_coconut_base_compose(until, (pure, 0, False)), 1), sinkList)) == (  #720 (line in Coconut source)
        "end", [1, 2])  #721 (line in Coconut source)
    assert out(CL.unfoldM(lambda n: pure(Just((n, n - 1)) if n else nothing), 2)) == [2, 1]  #723 (line in Coconut source)
    half = lambda n: Just(n // 2) if n % 2 == 0 else nothing  #724 (line in Coconut source)
    assert (  #725 (line in Coconut source)
        out(CL.mapMaybe(half), [1, 2, 4]) == [1, 2] == out(  #726 (line in Coconut source)
            CL.mapMaybeM(_coconut_base_compose(half, (pure, 0, False))), [1, 2, 4])  #727 (line in Coconut source)
        and out(CL.catMaybes, [Just(1), nothing]) == [1,])  #729 (line in Coconut source)
    total = lambda x, s: (s + x, (s, x))  #731 (line in Coconut source)
    assert (  #732 (line in Coconut source)
        runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), CL.mapAccum(total, 0)), sinkList))  #733 (line in Coconut source)
        == (3, [(0, 1), (1, 2)]))  #734 (line in Coconut source)
    assert (  #736 (line in Coconut source)
        out(CL.scanl(total, 0), [1, 2])  #737 (line in Coconut source)
        == [(0, 1), (1, 2)]  #738 (line in Coconut source)
        == out(CL.scanlM(lambda x, s: pure(total(x, s)), 0), [1, 2]))  #739 (line in Coconut source)
    assert runConduitPure(fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), CL.scan((_coconut.operator.add), 0)), sinkList)) == (  #741 (line in Coconut source)
        3, [1, 3])  #742 (line in Coconut source)
    assert (  #744 (line in Coconut source)
        runConduitPure(  #745 (line in Coconut source)
            fuseBoth((_coconut_op_U2e_U7c)(yieldMany([1, 2]), CL.scanM(lambda x, y: pure(x + y), 0)), sinkList))  #746 (line in Coconut source)
        == (3, [1, 3]))  #748 (line in Coconut source)
    assert (  #750 (line in Coconut source)
        out(CL.chunksOf(2), [1, 2, 3]) == [[1, 2], [3,]] and  #751 (line in Coconut source)
        (isinstance)(raised(lambda: CL.chunksOf(0)), ValueError))  #752 (line in Coconut source)
    assert (  #754 (line in Coconut source)
        out(CL.groupBy((_coconut.operator.eq)), "aabcc") == [["a", "a"], ["b",], ["c", "c"]]  #755 (line in Coconut source)
        and out(CL.groupBy((_coconut.operator.eq))) == [])  #756 (line in Coconut source)
    assert out(CL.groupOn1((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ()))), [1, 3, 2]) == [(1, [3,]), (2, [])] and out(CL.groupOn((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ()))), [1, 3, 2]) == [  #758 (line in Coconut source)
        NonEmpty(1, [3,]), NonEmpty(2, [])]  #759 (line in Coconut source)
    assert out(CL.sequence(CL.take(2)), [1, 2, 3]) == [[1, 2], [3,]]  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_module)  #706 (line in Coconut source)


def test_attoparsec() -> None:  #764 (line in Coconut source)
    numbers = (sepBy)(decimal, char(","))  #765 (line in Coconut source)
    assert res(sinkParser(numbers), ["1,2", "3,4;x", "y"]) == ([1, 23, 4], [";x", "y"])  #766 (line in Coconut source)
    assert (  #767 (line in Coconut source)
        res(sinkParser(numbers))[0] == []  #768 (line in Coconut source)
        and res(sinkParser(A8.takeByteString, empty=b""))[0] == b"")  #769 (line in Coconut source)
    lines = (_coconut_op_U3c_U2a)(decimal, endOfLine)  #771 (line in Coconut source)
    assert out(conduitParser(lines), ["12\n3", "4\n"]) == [  #772 (line in Coconut source)
        (PositionRange(Position(1, 1, 0), Position(2, 1, 3)), 12),  #773 (line in Coconut source)
        (PositionRange(Position(2, 1, 3), Position(3, 1, 6)), 34)]  #774 (line in Coconut source)
    assert (  #776 (line in Coconut source)
        show(Position(1, 2, 3)) == "1:2 (3)"  #777 (line in Coconut source)
        and show(  #778 (line in Coconut source)
            PositionRange(Position(1, 1, 0), Position(2, 1, 3))  #779 (line in Coconut source)
        ) == "1:1 (0)-2:1 (3)")  #780 (line in Coconut source)
    assert (  #782 (line in Coconut source)
        [(isinstance)(r, Right) for r in out(conduitParserEither(lines), ["1\n2\nx\n3\n",])]  #783 (line in Coconut source)
        == [True, True, False])  #784 (line in Coconut source)
    error: T.Any = res(  #786 (line in Coconut source)
        sinkParserEither((_coconut_op_U2a_U3e)(string("a\nbc"), ((_coconut_op_U3c_U3f_U3e)(char("d"), "dee")))), ["a\n", "bce"]  #787 (line in Coconut source)
        )[0].x  #788 (line in Coconut source)
    assert (error.errorContexts, error.errorPosition) == (  #789 (line in Coconut source)
        ["dee", "'d'"], Position(2, 3, 4))  #790 (line in Coconut source)
    assert str(error) == "2:3 (4): dee > 'd' > Failed reading: satisfy"  #792 (line in Coconut source)
    assert (  #793 (line in Coconut source)
        (isinstance)(  #795 (line in Coconut source)
        raised(lambda: unIO(runConduit((_coconut_op_U2e_U7c)(yield_("x"), sinkParser(decimal))))),  #794 (line in Coconut source)
        ParseError))  #795 (line in Coconut source)
    assert (  #797 (line in Coconut source)
        (isinstance)(  #799 (line in Coconut source)
        raised(lambda: runConduitPure((_coconut_op_U2e_U7c)(yield_("x"), sinkParser(decimal)))),  #798 (line in Coconut source)
        ParseError))  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_attoparsec)  #764 (line in Coconut source)


def test_chunking_laws() -> None:  #803 (line in Coconut source)
    def same(chunks: T.List[T.List[bool]], n: int) -> bool:  #804 (line in Coconut source)
        text = ["".join(["a\n"[x] for x in chunk]) for chunk in chunks]  #805 (line in Coconut source)
        whole = "".join(text)  #806 (line in Coconut source)
        return (  #807 (line in Coconut source)
            out(linesUnboundedC, text) == whole.split("\n")[  #808 (line in Coconut source)
                :-1 if whole.endswith("\n") or not whole else None]  #809 (line in Coconut source)
            and "".join(out(takeCE(n), text)) == whole[:max(n, 0)]  #811 (line in Coconut source)
            and out(chunksOfCE(abs(n) + 1), text) == [  #812 (line in Coconut source)
                whole[i:i + abs(n) + 1] for i in range(0, len(whole), abs(n) + 1)]  #813 (line in Coconut source)
            and "".join(res(dropCE(n), text)[1]) == whole[max(n, 0):])  #815 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"T": lambda: T, "bool": lambda: bool, "int": lambda: int})  #804 (line in Coconut source)


    assert isSuccess(unIO(quickCheckResult(same)))  #818 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chunking_laws)  #803 (line in Coconut source)
