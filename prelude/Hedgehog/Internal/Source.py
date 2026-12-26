#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ad7c859

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Source.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Source: where in a program things happened, and the source
code there, which failures are shown in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import linecache as _linecache  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import re as _re  #9 (line in Coconut source)
import sys as _sys  #10 (line in Coconut source)
import types as _types  #11 (line in Coconut source)

from prelude.GHC.Stack import _calling_frame  #13 (line in Coconut source)
from prelude.GHC.Stack import _is_program  #13 (line in Coconut source)
from prelude.GHC.Stack import _location  #13 (line in Coconut source)


class Span(_coconut.NamedTuple("Span", [("spanFile", 'str'), ("spanStartLine", 'int'), ("spanStartColumn", 'int'), ("spanEndLine", 'int'), ("spanEndColumn", 'int')])):  #16 (line in Coconut source)
    """
    data Span
    -- lines and columns count from 1, and the end column is after the end
    """  #26 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('spanFile', 'spanStartLine', 'spanStartColumn', 'spanEndLine', 'spanEndColumn')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        spanFile: str  #16 (line in Coconut source)
        spanStartLine: int  #16 (line in Coconut source)
        spanStartColumn: int  #16 (line in Coconut source)
        spanEndLine: int  #16 (line in Coconut source)
        spanEndColumn: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spanFile, spanStartLine, spanStartColumn, spanEndLine, spanEndColumn,) = _coconut.data_field_getters(5)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spanFile', 'spanStartLine', 'spanStartColumn', 'spanEndLine', 'spanEndColumn'))  #16 (line in Coconut source)

class Declaration(_coconut.NamedTuple("Declaration", [("file", 'str'), ("line", 'int'), ("source", 'T.Tuple[str, ...]')])):  #29 (line in Coconut source)
    """A top-level declaration: which file and line it starts at, and its lines."""  #30 (line in Coconut source)


    # In compiled Coconut, each line ends with a comment that says where it's from.
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('file', 'line', 'source')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        file: str  #29 (line in Coconut source)
        line: int  #29 (line in Coconut source)
        source: T.Tuple[str, ...]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file, line, source,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file', 'line', 'source'))  #29 (line in Coconut source)

_from_coconut = _re.compile(r"\s*#\s?\d+ \(line in Coconut source\)$")  #34 (line in Coconut source)


@memoize()  #37 (line in Coconut source)
def _lines_of(path: str) -> T.List[str]:  #38 (line in Coconut source)
    """A file's lines, or [] if it can't be read."""  #39 (line in Coconut source)
    return [_from_coconut.sub("", line.rstrip("\n")) for line in _linecache.getlines(path)]  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines_of)  #37 (line in Coconut source)


def _span_at(frame: _types.FrameType, line: int) -> Span:  #43 (line in Coconut source)
    """The span of the statement at a line of frame's code, in its Coconut source if that's there."""  #44 (line in Coconut source)
    found = _location(frame, line)  #45 (line in Coconut source)
    file, start = (  #46 (line in Coconut source)
        (found.srcLocFile, found.srcLocStartLine) if _os.path.exists(found.srcLocFile)  #47 (line in Coconut source)
        else (frame.f_code.co_filename, line))  #48 (line in Coconut source)
    lines = _lines_of(file)  #50 (line in Coconut source)
    text = lines[start - 1] if start <= len(lines) else ""  #51 (line in Coconut source)
    end = _statement_end(lines, start, start, 0)  #52 (line in Coconut source)
    end_text = lines[end - 1] if end <= len(lines) else ""  #53 (line in Coconut source)
    return Span(  #54 (line in Coconut source)
        file, start, len(text) - len(text.lstrip()) + 1, end, len(end_text.rstrip()) + 1)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span_at)  #43 (line in Coconut source)


_strings = _re.compile(r"""'(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*"|#.*""")  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _statement_end(lines: T.List[str], start: int, line: int, depth: int) -> int:  #62 (line in Coconut source)
    """The line that the statement at start ends on, going by its brackets."""  #63 (line in Coconut source)
    while True:  #62 (line in Coconut source)
        if line > min(len(lines), start + 50):  #64 (line in Coconut source)
            return start  #65 (line in Coconut source)
        code = _strings.sub("", lines[line - 1])  #66 (line in Coconut source)
        now = depth + sum(map(code.count, "([{")) - sum(map(code.count, ")]}"))  #67 (line in Coconut source)
        if now <= 0:  #68 (line in Coconut source)
            return line  #68 (line in Coconut source)
        try:  #68 (line in Coconut source)
            _coconut_tre_check_0 = _statement_end is _coconut_recursive_func_0  #68 (line in Coconut source)
        except _coconut.NameError:  #68 (line in Coconut source)
            _coconut_tre_check_0 = False  #68 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #68 (line in Coconut source)
            (lines, start, line, depth,) = (lines, start, line + 1, now,)  #68 (line in Coconut source)
            continue  #68 (line in Coconut source)
        else:  #68 (line in Coconut source)
            return _coconut_tail_call_of(_statement_end)(lines, start, line + 1, now)  #68 (line in Coconut source)
        return None  #62 (line in Coconut source)


_coconut_recursive_func_0 = _statement_end  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statement_end)  #62 (line in Coconut source)


def getCaller() -> _coconut.typing.Optional[Span]:  #71 (line in Coconut source)
    """
    getCaller :: CallStack -> Maybe Span
    -- where Hedgehog was called from
    """  #75 (line in Coconut source)
    frame = _calling_frame("prelude.Hedgehog", _sys._getframe(1))  #76 (line in Coconut source)
    return None if frame is None else _span_at(frame, frame.f_lineno)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCaller)  #71 (line in Coconut source)


def raisedAt(err: BaseException) -> _coconut.typing.Optional[Span]:  #80 (line in Coconut source)
    """The line of the program, rather than of the prelude, that an exception came through first."""  #81 (line in Coconut source)
    return next((  #82 (line in Coconut source)
            _span_at(tb.tb_frame, tb.tb_lineno)  #84 (line in Coconut source)
            for tb in _traceback(err.__traceback__)  #85 (line in Coconut source)
            if _is_program(tb.tb_frame)),  #86 (line in Coconut source)
        None)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raisedAt)  #80 (line in Coconut source)


def _traceback(tb: _coconut.typing.Optional[_types.TracebackType]) -> _coconut.typing.Iterable[_types.TracebackType]:  #92 (line in Coconut source)
    return () if tb is None else _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (tb,), lambda: _traceback(tb.tb_next))))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traceback)  #92 (line in Coconut source)


_starts = _re.compile(r"[^\W\d]|@|\\")  #96 (line in Coconut source)


def _is_start(line: str) -> bool:  #99 (line in Coconut source)
    return _starts.match(line) is not None  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_start)  #99 (line in Coconut source)


def readDeclaration(span: Span) -> _coconut.typing.Optional[Declaration]:  #102 (line in Coconut source)
    """
    readDeclaration :: MonadIO m => FilePath -> LineNo -> m (Maybe (String, Pos String))
    -- the top-level declaration that a span is in
    """  #106 (line in Coconut source)
    lines = _lines_of(span.spanFile)  #107 (line in Coconut source)
    if not span.spanEndLine <= len(lines):  #108 (line in Coconut source)
        return None  #109 (line in Coconut source)
    before = [i for i in range(span.spanStartLine) if _is_start(lines[i])]  #110 (line in Coconut source)
    first = _decorated(lines, before[-1]) if before else 0  #111 (line in Coconut source)
    after = next((  #112 (line in Coconut source)
            i  #114 (line in Coconut source)
            for i in range(span.spanEndLine, len(lines))  #115 (line in Coconut source)
            if lines[i] and not lines[i][0].isspace()),  #116 (line in Coconut source)
        len(lines))  #118 (line in Coconut source)
    # (a closing bracket at the start of a line is still part of the declaration)
    end = after + 1 if after < len(lines) and lines[after][0] in ")]}" else after  #121 (line in Coconut source)
    return Declaration(  #122 (line in Coconut source)
        _relative(span.spanFile), first + 1, tuple(_without_blanks(lines[first:end])))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDeclaration)  #102 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _decorated(lines: T.List[str], i: int) -> int:  #127 (line in Coconut source)
    """The line where the decorators of what starts at line i do."""  #128 (line in Coconut source)
    while True:  #127 (line in Coconut source)
        if i > 0 and lines[i - 1].startswith("@"):  #129 (line in Coconut source)
            try:  #129 (line in Coconut source)
                _coconut_tre_check_0 = _decorated is _coconut_recursive_func_1  #129 (line in Coconut source)
            except _coconut.NameError:  #129 (line in Coconut source)
                _coconut_tre_check_0 = False  #129 (line in Coconut source)
            if _coconut_tre_check_0:  #129 (line in Coconut source)
                (lines, i,) = (lines, i - 1,)  #129 (line in Coconut source)
                continue  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                return _coconut_tail_call_of(_decorated)(lines, i - 1)  #129 (line in Coconut source)
        return i  #129 (line in Coconut source)
        return None  #127 (line in Coconut source)


_coconut_recursive_func_1 = _decorated  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decorated)  #127 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _without_blanks(lines: T.List[str]) -> T.List[str]:  #132 (line in Coconut source)
    while True:  #132 (line in Coconut source)
        if lines and not lines[-1].strip():  #133 (line in Coconut source)
            try:  #133 (line in Coconut source)
                _coconut_tre_check_0 = _without_blanks is _coconut_recursive_func_2  #133 (line in Coconut source)
            except _coconut.NameError:  #133 (line in Coconut source)
                _coconut_tre_check_0 = False  #133 (line in Coconut source)
            if _coconut_tre_check_0:  #133 (line in Coconut source)
                (lines,) = (lines[:-1],)  #133 (line in Coconut source)
                continue  #133 (line in Coconut source)
            else:  #133 (line in Coconut source)
                return _coconut_tail_call_of(_without_blanks)(lines[:-1])  #133 (line in Coconut source)
        return lines  #133 (line in Coconut source)
        return None  #132 (line in Coconut source)


_coconut_recursive_func_2 = _without_blanks  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_blanks)  #132 (line in Coconut source)


def _relative(path: str) -> str:  #136 (line in Coconut source)
    """The path from the current directory, if it's in there."""  #137 (line in Coconut source)
    _coconut_where_rel_0 = _os.path.relpath(path)  #139 (line in Coconut source)


    return _coconut_where_rel_0 if not _coconut_where_rel_0.startswith("..") else path  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relative)  #136 (line in Coconut source)


__all__ = [  #142 (line in Coconut source)
    "Span",  #143 (line in Coconut source)
    "Declaration",  #144 (line in Coconut source)
    "getCaller",  #145 (line in Coconut source)
    "raisedAt",  #146 (line in Coconut source)
    "readDeclaration"]  #147 (line in Coconut source)
