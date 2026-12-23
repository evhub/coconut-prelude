#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x434e8060

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_conduit_extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the modules of the conduit-extra package (except for Data.Conduit.Attoparsec)."""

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



import gzip as _gzip  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)
import zlib as _zlib  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude.Conduit import *  # NOQA (every name)  #8 (line in Coconut source)
from prelude.Conduit import _coconut_op_U2e_U7c  #9 (line in Coconut source)
from prelude.Control.Exception import throwIO  #10 (line in Coconut source)
from prelude.Control.Foldl import impurely  #11 (line in Coconut source)
from prelude.Control.Foldl import purely  #11 (line in Coconut source)
from prelude.Data.Conduit.Foldl import sinkFold  #12 (line in Coconut source)
from prelude.Data.Conduit.Foldl import sinkFoldM  #12 (line in Coconut source)
from prelude.Data.Conduit.Process import ProcessExitedUnsuccessfully  #13 (line in Coconut source)
from prelude.Data.Conduit.Process import sourceCmdWithConsumer  #13 (line in Coconut source)
from prelude.Data.Conduit.Process import sourceCmdWithStreams  #13 (line in Coconut source)
from prelude.Data.Conduit.Process import sourceProcessWithStreams  #13 (line in Coconut source)
from prelude.Data.Conduit.Process import withCheckedProcessCleanup  #13 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #20 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #20 (line in Coconut source)
from prelude.System.Process import proc  #21 (line in Coconut source)
from prelude.System.Process import shell  #21 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #22 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #22 (line in Coconut source)
from prelude.tests.helpers import raised  #23 (line in Coconut source)
import prelude.Control.Foldl as L  #24 (line in Coconut source)
import prelude.Data.Conduit.Binary as CB  #25 (line in Coconut source)
import prelude.Data.Conduit.Text as CT  #26 (line in Coconut source)
import prelude.Data.Conduit.Zlib as CZ  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def out(p: T.Any, xs: T.Any=()) -> list:  #30 (line in Coconut source)
    return _coconut_tail_call_of(runConduitPure)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany(xs), p), sinkList))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(out)  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def res(p: T.Any, xs: T.Any=()) -> T.Any:  #33 (line in Coconut source)
    return _coconut_tail_call_of(runConduitPure)((_coconut_op_U2e_U7c)(yieldMany(xs), p.__bind__(lambda x: sinkList.__fmap__(lambda rest: (x, rest)))))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(res)  #33 (line in Coconut source)


def test_foldl() -> None:  #37 (line in Coconut source)
    assert res(purely(sinkFold, L.mean), [1, 2, 3])[0] == 2  #38 (line in Coconut source)
    assert unIO(runConduit((_coconut_op_U2e_U7c)(yieldMany([1, 2]), impurely(sinkFoldM, L.generalize(L.sum))))) == 3  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldl)  #37 (line in Coconut source)


def test_zlib() -> None:  #42 (line in Coconut source)
    data = [b"hello " * 1000, b"", b"world"]  #43 (line in Coconut source)
    assert _gzip.decompress(b"".join(out(CZ.gzip, data))) == b"".join(data)  #44 (line in Coconut source)
    assert (  #45 (line in Coconut source)
        b"".join(out((_coconut_op_U2e_U7c)(CZ.compress(9, CZ.defaultWindowBits), CZ.decompress(CZ.defaultWindowBits)), data))  #46 (line in Coconut source)
        == b"".join(data))  #47 (line in Coconut source)
# it can be run again
    twice = (_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(CZ.gzip, CZ.ungzip), sinkLazy)  #50 (line in Coconut source)
    assert [res(twice, data)[0] for _ in range(2)] == [b"".join(data),] * 2  #51 (line in Coconut source)
# what comes after the compressed data is left
    packed = _gzip.compress(b"abc")  #53 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(CZ.ungzip, sinkLazy), [packed[:5], packed[5:] + b"more"]) == (b"abc", [b"more",])  #54 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(CZ.ungzip, sinkLazy), [packed, b"more"]) == (b"abc", [b"more",])  #55 (line in Coconut source)
    assert b"".join(out(CZ.multiple(CZ.ungzip), [packed + packed[:3], packed[3:]])) == b"abcabc"  #56 (line in Coconut source)
# something small can decompress to something big, but it comes in pieces
    assert max((len(x) for x in out(CZ.ungzip, [_gzip.compress(bytes(10**6)),]))) == 32752  #58 (line in Coconut source)
    assert (isinstance)(raised(lambda: out(CZ.ungzip, [b"not gzip",])), _zlib.error) and out(CZ.gzip) == []  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zlib)  #42 (line in Coconut source)


def test_zlib_flushing() -> None:  #62 (line in Coconut source)
    packed = out(CZ.compressFlush(5, CZ.WindowBits(-15)), [Chunk(b"ab"), Flush_(), Chunk(b"c")])  #63 (line in Coconut source)
    assert packed[1] == Flush_() and out(CZ.decompressFlush(CZ.WindowBits(-15)), packed[:2]) == [  #64 (line in Coconut source)
        Chunk(b"ab"), Flush_()]  #65 (line in Coconut source)
    assert out(CZ.decompressFlush(CZ.WindowBits(-15)), packed) == [Chunk(b"ab"), Flush_(), Chunk(b"c")]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zlib_flushing)  #62 (line in Coconut source)


def test_encodings() -> None:  #70 (line in Coconut source)
    text = "aé漢😀"  #71 (line in Coconut source)
    codecs = [CT.utf8, CT.utf16_le, CT.utf16_be, CT.utf32_le, CT.utf32_be]  #72 (line in Coconut source)

    def one_by_one(codec: T.Any) -> str:  #74 (line in Coconut source)
        return "".join(out((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(CT.encode(codec), chunksOfCE(1)), CT.decode(codec)), [text,]))  #74 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one_by_one, None, lambda: {"T": lambda: T, "str": lambda: str})  #74 (line in Coconut source)


    assert [one_by_one(codec) for codec in codecs] == [text,] * 5  #76 (line in Coconut source)
    assert (  #77 (line in Coconut source)
        out((_coconut_op_U2e_U7c)(CT.encode(CT.iso8859_1), CT.decode(CT.iso8859_1)), ["é",]) == ["é",]  #78 (line in Coconut source)
        and out(CT.encode(CT.ascii), ["a",]) == [b"a",])  #79 (line in Coconut source)
    failure: T.Any = raised(lambda: out(CT.encode(CT.ascii), ["ab", "cé"]))  #81 (line in Coconut source)
    assert (isinstance)(failure, CT.EncodeException) and failure.args[1] == "é" and show(CT.utf8) == 'Codec "UTF-8"'  #82 (line in Coconut source)
    invalid: T.Any = raised(lambda: out(CT.decode(CT.utf8), [b"ab", b"c\xffdefgh"]))  #83 (line in Coconut source)
    assert (isinstance)(invalid, CT.NewDecodeException) and invalid.args == ("UTF-8", 3, b"\xffdef")  #84 (line in Coconut source)
    unfinished: T.Any = raised(lambda: out(CT.decode(CT.utf16_le), [b"a\0b",]))  #85 (line in Coconut source)
    assert (isinstance)(unfinished, CT.TextException) and unfinished.args[1] == 2  #86 (line in Coconut source)
    marks = [b"\xef\xbb\xbf", b"\xff\xfe", b"\xfe\xff", b"\xff\xfe\0\0", b"\0\0\xfe\xff"]  #87 (line in Coconut source)
    assert ["".join(out(CT.detectUtf, [mark[:1], mark[1:] + codec.encoder(text)])) for mark, codec in zip(  #88 (line in Coconut source)
        marks, [CT.utf8, CT.utf16_le, CT.utf16_be, CT.utf32_le, CT.utf32_be]  #89 (line in Coconut source)
        )] == [text,] * 5  #90 (line in Coconut source)
    assert out(CT.detectUtf, [b"a", b"b"]) == ["ab",] and out(CT.detectUtf) == []  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encodings)  #70 (line in Coconut source)


def test_text_lines() -> None:  #94 (line in Coconut source)
    assert out(CT.lines, ["ab\nc", "d\n\n"]) == ["ab", "cd", ""] == out(CT.linesBounded(2), ["ab\nc", "d\n\n"])  #95 (line in Coconut source)
    assert (isinstance)(raised(lambda: out(CT.linesBounded(2), ["ab\nc", "de"])), CT.LengthExceeded)  #96 (line in Coconut source)
    assert res(CT.withLine(sinkLazy), ["ab\r\nc",]) == (Just("ab"), ["c",]) and res(CT.withLine(sinkLazy)) == (  #97 (line in Coconut source)
        nothing, [])  #98 (line in Coconut source)
    assert res(CT.foldLines(lambda n: headCE.__fmap__(lambda x: n + [x,]), []), ["ab\n", "\ncd"])[0] == [  #100 (line in Coconut source)
        Just("a"), nothing, Just("c")]  #101 (line in Coconut source)
    assert res((_coconut_op_U2e_U7c)(CT.take(2), sinkLazy), ["abc",]) == ("ab", ["c",])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_lines)  #94 (line in Coconut source)


def test_binary(tmp_path: T.Any) -> None:  #106 (line in Coconut source)
    assert (  #107 (line in Coconut source)
        res(CB.take(3), [b"ab", b"cd"]) == (b"abc", [b"d",])  #108 (line in Coconut source)
        and res((_coconut_op_U2e_U7c)(CB.isolate(3), CB.sinkLbs), [b"ab", b"cd"]) == (b"abc", [b"d",]))  #109 (line in Coconut source)
    assert res(CB.head, [b"ab",]) == (Just(97), [b"b",]) and out(CB.lines, [b"a\nb",]) == [b"a", b"b"]  #111 (line in Coconut source)
    path = str(tmp_path / "a")  #112 (line in Coconut source)
    unIO(runConduitRes((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(yieldMany([b"0123", b"456789"]), CB.conduitFile(path)), CB.sinkFile(path + "b"))))  #113 (line in Coconut source)
    assert (tmp_path / "a").read_bytes() == b"0123456789" == (tmp_path / "ab").read_bytes()  #114 (line in Coconut source)
    ranges = [(Just(2), Just(3)), (nothing, Just(20)), (Just(8), nothing), (nothing, Just(0))]  #115 (line in Coconut source)
    assert [unIO(runConduitRes((_coconut_op_U2e_U7c)(CB.sourceFileRange(path, start, most), CB.sinkLbs))) for start, most in ranges] == [  #116 (line in Coconut source)
        b"234", b"0123456789", b"89", b""]  #117 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((((_coconut_op_U2e_U7c)(source, sinkList)).__fmap__(lambda xs: (n, xs)))) for  #120 (line in Coconut source)
            [n, source] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        @_coconut_tco  #119 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #119 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
            _coconut_match_check_0 = False  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #119 (line in Coconut source)
                n = _coconut_sentinel  #119 (line in Coconut source)
                source = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #119 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #119 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0[0]  #119 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_0[1]  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                n = _coconut_match_set_name_n  #119 (line in Coconut source)
                source = _coconut_match_set_name_source  #119 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #119 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'cached = (yieldMany([b"ab", b"c"]) .| CB.sinkCacheLength).__bind__(def ((n, source)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
            if _coconut_match_check_0 is False:  #119 (line in Coconut source)
                raise _coconut_FunctionMatchError('cached = (yieldMany([b"ab", b"c"]) .| CB.sinkCacheLength).__bind__(def ((n, source)) => (', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
            return _coconut_tail_call_of(((_coconut_op_U2e_U7c)(source, sinkList)).__fmap__)(lambda xs: (n, xs))  #120 (line in Coconut source)

    cached = ((_coconut_op_U2e_U7c)(yieldMany([b"ab", b"c"]), CB.sinkCacheLength)).__bind__(((lambda _coconut_lambda_arg_0: ([((((_coconut_op_U2e_U7c)(  #119 (line in Coconut source)
        source, sinkList)).__fmap__(lambda xs: (n, xs)))) for  #120 (line in Coconut source)
        [n, source] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #119 (line in Coconut source)
    assert unIO(runConduitRes(cached)) == (3, [b"abc",])  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary)  #106 (line in Coconut source)


def test_processes() -> None:  #125 (line in Coconut source)
    assert unIO(sourceCmdWithConsumer("printf 'a\\nb'; exit 3", (_coconut_op_U2e_U7c)(linesUnboundedAsciiC, sinkList))) == (  #126 (line in Coconut source)
        ExitFailure(3), [b"a", b"b"])  #127 (line in Coconut source)
    assert (unIO(sourceCmdWithConsumer("yes", CB.take(3))))[1] == b"y\ny"  #129 (line in Coconut source)
    copied = sourceCmdWithStreams("cat; echo err >&2", yieldMany([b"x" * 100000,] * 5), lengthCE, sinkLazy)  #130 (line in Coconut source)
    assert unIO(copied) == (ExitSuccess(), 500000, b"err\n")  #131 (line in Coconut source)
# one that doesn't read its input, and a consumer that fails while the process waits
    assert unIO(sourceCmdWithStreams("true", yieldMany([b"x" * 100000,] * 5), sinkNull, sinkNull))[0] == ExitSuccess()  #133 (line in Coconut source)
    failing = sourceProcessWithStreams(proc("cat", []), pure(()), liftIO(throwIO(ValueError("no"))), sinkNull)  #134 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(failing)), ValueError)  #135 (line in Coconut source)
    waiting = sourceProcessWithStreams(proc("sleep", ["30",]), pure(()), liftIO(throwIO(ValueError("no"))), sinkNull)  #136 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(waiting)), ValueError)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_processes)  #125 (line in Coconut source)


def test_checked_processes() -> None:  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def talk(stdin: T.Any, stdout: T.Any, _stderr: T.Any) -> T.Any:  #141 (line in Coconut source)
        sink, close = stdin  #142 (line in Coconut source)
        return _coconut_tail_call_of((bind))((seqM)(runConduit((_coconut_op_U2e_U7c)(yield_(b"hi\n"), sink)), runConduit((_coconut_op_U2e_U7c)(stdout, headC))), (lambda x: close.__fmap__(const(x))))  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"T": lambda: T})  #141 (line in Coconut source)


    assert unIO(withCheckedProcessCleanup(proc("cat", []), talk)) == Just(b"hi\n")  #145 (line in Coconut source)
    error: T.Any = raised(lambda: unIO(withCheckedProcessCleanup(shell("cat; exit 2"), talk)))  #146 (line in Coconut source)
    assert (isinstance)(error, ProcessExitedUnsuccessfully) and error.exitCode == ExitFailure(2)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checked_processes)  #140 (line in Coconut source)


def test_laws() -> None:  #150 (line in Coconut source)
    def packing(chunks: T.List[T.List[int]]) -> bool:  #151 (line in Coconut source)
        data = [bytes((x % 256 for x in chunk)) for chunk in chunks]  #152 (line in Coconut source)
        return b"".join(out((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(CZ.gzip, chunksOfCE(3)), CZ.ungzip), data)) == b"".join(data)  #153 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(packing, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #151 (line in Coconut source)


    assert isSuccess(unIO(quickCheckResult(packing)))  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_laws)  #150 (line in Coconut source)
