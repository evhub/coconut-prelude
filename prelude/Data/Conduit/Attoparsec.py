#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x493d78f9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Conduit/Attoparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.Attoparsec (from the conduit-extra package): parsing the input of
a conduit with an attoparsec parser, of strs or of bytes, however it's divided
into chunks.

    runConduitRes(C.sourceFile("numbers") .| sinkParser(sepBy(decimal, endOfLine)))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #12 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Parser  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import IResult  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Done  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Fail  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Partial  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parse  #13 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #14 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #14 (line in Coconut source)
from prelude.Data.Conduit import Sink  #14 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  #14 (line in Coconut source)
from prelude.Data.Conduit import fuse  #14 (line in Coconut source)
from prelude.Data.Conduit import leftover  #14 (line in Coconut source)
from prelude.Data.Conduit import _Action  #14 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #14 (line in Coconut source)
from prelude.Data.Conduit import _done  #14 (line in Coconut source)
from prelude.Data.Conduit import _Return  #14 (line in Coconut source)
from prelude.Data.Conduit import _Then  #14 (line in Coconut source)
from prelude.Data.Conduit import _Under  #14 (line in Coconut source)
from prelude.Data.Conduit import _Yield  #14 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #30 (line in Coconut source)



class Position(_coconut.NamedTuple("Position", [("posLine", 'int'), ("posCol", 'int'), ("posOffset", 'int')])):  #33 (line in Coconut source)
    """
    data Position = Position {posLine :: Int, posCol :: Int, posOffset :: Int}
    -- lines and columns count from 1, and the offset from 0
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('posLine', 'posCol', 'posOffset')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        posLine: int  #33 (line in Coconut source)
        posCol: int  #33 (line in Coconut source)
        posOffset: int  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (posLine, posCol, posOffset,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    def __show__(self) -> str:  #38 (line in Coconut source)
        return f"{self.posLine}:{self.posCol} ({self.posOffset})"  #38 (line in Coconut source)


    def after(self, chunk: _coconut.typing.Union[str, bytes]) -> Position:  #40 (line in Coconut source)
        """The position after chunk, which starts at this one."""  #41 (line in Coconut source)
        newline: T.Any = "\n" if (_coconut.isinstance)(chunk, str) else b"\n"  #42 (line in Coconut source)
        lines = chunk.count(newline)  #43 (line in Coconut source)
        start = 1 if lines else self.posCol  #44 (line in Coconut source)
        return Position(  #45 (line in Coconut source)
            self.posLine + lines,  #46 (line in Coconut source)
            start + len(chunk) - (chunk.rfind(newline) + 1),  #47 (line in Coconut source)
            self.posOffset + len(chunk))  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('posLine', 'posCol', 'posOffset'))  #45 (line in Coconut source)

class PositionRange(_coconut.NamedTuple("PositionRange", [("posRangeStart", 'Position'), ("posRangeEnd", 'Position')])):  #52 (line in Coconut source)
    """
    data PositionRange = PositionRange {posRangeStart :: Position, posRangeEnd :: Position}
    """  #55 (line in Coconut source)

    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('posRangeStart', 'posRangeEnd')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        posRangeStart: Position  #52 (line in Coconut source)
        posRangeEnd: Position  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (posRangeStart, posRangeEnd,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

    def __show__(self) -> str:  #57 (line in Coconut source)
        return (f"{self.posRangeStart.__show__()}-{self.posRangeEnd.__show__()}")  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('posRangeStart', 'posRangeEnd'))  #57 (line in Coconut source)

class ParseError(Exception):  #62 (line in Coconut source)
    """
    data ParseError = ParseError {errorContexts :: [String], errorMessage :: String, errorPosition :: Position}
    """  #65 (line in Coconut source)

    def __init__(  #67 (line in Coconut source)
        self,  #68 (line in Coconut source)
        errorContexts: T.List[str],  #69 (line in Coconut source)
        errorMessage: str,  #70 (line in Coconut source)
        errorPosition: Position  #71 (line in Coconut source)
        ) -> None:  #72 (line in Coconut source)
        super().__init__(errorContexts, errorMessage, errorPosition)  #73 (line in Coconut source)
        self.errorContexts = errorContexts  # NOQA (an exception's own fields)  #74 (line in Coconut source)
        self.errorMessage = errorMessage  # NOQA  #75 (line in Coconut source)
        self.errorPosition = errorPosition  # NOQA  #76 (line in Coconut source)


    def __str__(self) -> str:  #78 (line in Coconut source)
        return (f"{self.errorPosition.__show__()}: {' > '.join([*self.errorContexts, self.errorMessage])}")  #79 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #78 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

_start = Position(1, 1, 0)  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def sinkParser(p: Parser[T.Any], empty: _coconut.typing.Union[str, bytes]="") -> Sink[T.Any, T.Any]:  #86 (line in Coconut source)
    """
    sinkParser :: (AttoparsecInput a, MonadThrow m) => Parser a b -> ConduitT a o m b
    -- throws a ParseError if it fails. What the parser doesn't read is put back.
    --  If p is a parser of bytes, and there might not be any input at all,
    --  empty should be b"".
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(sinkParserEither(p, empty), _Then(_or_throw))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkParser)  #86 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def sinkParserEither(  #96 (line in Coconut source)
    p: Parser[T.Any],  #97 (line in Coconut source)
    empty: _coconut.typing.Union[str, bytes]=""  #98 (line in Coconut source)
    ) -> Sink[T.Any, Either[ParseError, T.Any]]:  #99 (line in Coconut source)
    """
    sinkParserEither :: (AttoparsecInput a, Monad m) => Parser a b -> ConduitT a o m (Either ParseError b)
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_feeding(_start, empty, _coconut_partial(parse, p)).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut.operator.itemgetter((1))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkParserEither)  #96 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def conduitParser(p: Parser[T.Any]) -> Conduit[T.Any, (_coconut.typing.Tuple[PositionRange, T.Any])]:  #106 (line in Coconut source)
    """
    conduitParser :: (AttoparsecInput a, MonadThrow m) => Parser a b -> ConduitT a (PositionRange, b) m ()
    -- runs the parser again and again until the input ends, and yields its
    --  results with where they were
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(  #112 (line in Coconut source)
        conduitParserEither(p),  #113 (line in Coconut source)
        awaitForever(lambda result: _Under(_or_throw(result), _Then(_Yield))))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitParser)  #106 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def conduitParserEither(  #118 (line in Coconut source)
    p: Parser[T.Any]  #119 (line in Coconut source)
    ) -> Conduit[T.Any, Either[ParseError, (_coconut.typing.Tuple[PositionRange, T.Any])]]:  #120 (line in Coconut source)
    """
    conduitParserEither :: (Monad m, AttoparsecInput a) => Parser a b -> ConduitT a (Either ParseError (PositionRange, b)) m ()
    -- conduitParser, but yields the error at the end if the parser fails
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_parsing_all)(p, _start)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conduitParserEither)  #118 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _parsing_all(p: Parser[T.Any], pos: Position) -> _C:  #128 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        @_coconut_tco  #130 (line in Coconut source)
        def _coconut_where_on_input_0(chunk: Maybe[T.Any]) -> _C:  #130 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
            if _coconut.isinstance(chunk, Just):  #132 (line in Coconut source)
                _coconut_case_chunk_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(chunk))[0]  #132 (line in Coconut source)
                return _Under(  #132 (line in Coconut source)
                    leftover(_coconut_case_chunk_0),  #133 (line in Coconut source)
                    _Then(lambda _: _Under(_feeding(pos, _coconut_case_chunk_0[:0], _coconut_partial(parse, p)), _Then(_coconut_where_go_on_0))))  #134 (line in Coconut source)
            return _done  #136 (line in Coconut source)

    else:  #130 (line in Coconut source)
        @_coconut_tco  #130 (line in Coconut source)
        @_coconut_match_params('1 chunk', {"chunk": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #130 (line in Coconut source)
        def _coconut_where_on_input_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
            if not _coconut_match_check_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #132 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #132 (line in Coconut source)
                            _coconut_match_set_name_chunk = _coconut_match_temp_1[0]  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_0 = True  #132 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #132 (line in Coconut source)
                            _coconut_match_check_0 = None  #132 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    chunk = _coconut_match_set_name_chunk  #132 (line in Coconut source)

                    return _coconut_tail_call_of(_Under)(  #132 (line in Coconut source)
                        leftover(chunk),  #133 (line in Coconut source)
                        _Then(lambda _: _Under(_feeding(pos, chunk[:0], _coconut_partial(parse, p)), _Then(_coconut_where_go_on_0))))  #134 (line in Coconut source)

            if not _coconut_match_check_0:  #136 (line in Coconut source)
                if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_match_check_0:  #136 (line in Coconut source)

                    return _done  #136 (line in Coconut source)


            if not _coconut_match_check_0:  #130 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #130 (line in Coconut source)




    if TYPE_CHECKING:  #138 (line in Coconut source)
        @_coconut_tco  #138 (line in Coconut source)
        def _coconut_where_go_on_0(result: Either[ParseError, (_coconut.typing.Tuple[Position, T.Any])]) -> _C:  #138 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
            if _coconut.isinstance(result, Right) and _coconut.bool():  #140 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #140 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #140 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 2  #140 (line in Coconut source)
                end = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
                x = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
                return _Under(  #141 (line in Coconut source)
                    _Yield(Right((PositionRange(pos, end), x))),  #142 (line in Coconut source)
                    _Then(lambda _: _parsing_all(p, end)))  #143 (line in Coconut source)
            failed = result  #145 (line in Coconut source)
            return _Yield(failed)  #145 (line in Coconut source)


    else:  #138 (line in Coconut source)
        @_coconut_tco  #138 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": 'Either[ParseError, (_coconut.typing.Tuple[Position, T.Any])]', "return": '_C'}, closure={"Either": lambda: Either, "ParseError": lambda: ParseError, "_coconut": lambda: _coconut, "Position": lambda: Position, "T": lambda: T, "_C": lambda: _C})  #138 (line in Coconut source)
        def _coconut_where_go_on_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #138 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
            if not _coconut_match_check_1:  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #140 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #140 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #140 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #140 (line in Coconut source)
                                _coconut_match_set_name_end = _coconut_match_temp_4[0]  #140 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_4[1]  #140 (line in Coconut source)
                                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                    _coconut_match_check_1 = True  #140 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #140 (line in Coconut source)
                            _coconut_match_check_1 = None  #140 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #140 (line in Coconut source)
                if _coconut_match_check_1:  #140 (line in Coconut source)
                    end = _coconut_match_set_name_end  #140 (line in Coconut source)
                    x = _coconut_match_set_name_x  #140 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #140 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((end, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)

                    return _coconut_tail_call_of(_Under)(  #141 (line in Coconut source)
                        _Yield(Right((PositionRange(pos, end), x))),  #142 (line in Coconut source)
                        _Then(lambda _: _parsing_all(p, end)))  #143 (line in Coconut source)

            if not _coconut_match_check_1:  #145 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("failed" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("failed")  #145 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_temp_5  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_1 = True  #145 (line in Coconut source)
                if _coconut_match_check_1:  #145 (line in Coconut source)
                    failed = _coconut_match_set_name_failed  #145 (line in Coconut source)

                    return _coconut_tail_call_of(_Yield)(failed)  #145 (line in Coconut source)



            if not _coconut_match_check_1:  #138 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #138 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_0)  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsing_all)  #128 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _or_throw(result: Either[ParseError, T.Any]) -> _C:  #148 (line in Coconut source)
    if (isinstance)(result, Right):  #149 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(result.x)  #149 (line in Coconut source)
    return _coconut_tail_call_of(_Action)(throwM(result.x))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_throw)  #148 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _feeding(  #152 (line in Coconut source)
    pos: Position,  #153 (line in Coconut source)
    empty: _coconut.typing.Union[str, bytes],  #154 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any], IResult]  #155 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, Either[ParseError, (_coconut.typing.Tuple[Position, T.Any])]]:  #156 (line in Coconut source)
    """Gives chunks to run, the next of which starts at pos: the parser's result, and where it ended."""  #157 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        @_coconut_tco  #159 (line in Coconut source)
        def _coconut_where_on_input_1(chunk: Maybe[T.Any]) -> _C:  #159 (line in Coconut source)

            _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
            if _coconut.isinstance(chunk, Just):  #161 (line in Coconut source)
                _coconut_case_chunk_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(chunk))[0]  #161 (line in Coconut source)
                return (_parsed(pos, _coconut_case_chunk_1, run(_coconut_case_chunk_1)) if _coconut_case_chunk_1 else _feeding(pos, empty, run))  #162 (line in Coconut source)
            return _ended(pos, empty, run(empty))  #164 (line in Coconut source)


    else:  #159 (line in Coconut source)
        @_coconut_tco  #159 (line in Coconut source)
        @_coconut_match_params('1 chunk', {"chunk": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #159 (line in Coconut source)
        def _coconut_where_on_input_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #159 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
            if not _coconut_match_check_2:  #161 (line in Coconut source)
                if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #161 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #161 (line in Coconut source)
                            _coconut_match_set_name_chunk = _coconut_match_temp_7[0]  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_2 = True  #161 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #161 (line in Coconut source)
                            _coconut_match_check_2 = None  #161 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #161 (line in Coconut source)
                if _coconut_match_check_2:  #161 (line in Coconut source)
                    chunk = _coconut_match_set_name_chunk  #161 (line in Coconut source)

                    if chunk:  #162 (line in Coconut source)
                        return _coconut_tail_call_of(_parsed)(pos, chunk, run(chunk))  #162 (line in Coconut source)
                    return _coconut_tail_call_of(_feeding)(pos, empty, run)  #162 (line in Coconut source)

            if not _coconut_match_check_2:  #164 (line in Coconut source)
                if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_2 = True  #164 (line in Coconut source)
                if _coconut_match_check_2:  #164 (line in Coconut source)

                    return _coconut_tail_call_of(_ended)(pos, empty, run(empty))  #164 (line in Coconut source)



            if not _coconut_match_check_2:  #159 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #159 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_1)  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feeding)  #152 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _parsed(pos: Position, chunk: T.Any, result: IResult) -> _C:  #167 (line in Coconut source)
    _coconut_case_match_to_0 = result  #168 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #169 (line in Coconut source)
    if TYPE_CHECKING:  #169 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #169 (line in Coconut source)
        _coconut_match_set_name_resume = _coconut.unmatched  #169 (line in Coconut source)
        resume = _coconut.unmatched  #169 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #169 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #169 (line in Coconut source)
            _coconut_match_set_name_resume = _coconut_match_temp_8[0]  #169 (line in Coconut source)
            _coconut_case_match_check_0 = True  #169 (line in Coconut source)
    if _coconut_case_match_check_0:  #169 (line in Coconut source)
        resume = _coconut_match_set_name_resume  #169 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #169 (line in Coconut source)
        return _coconut_tail_call_of(_feeding)(pos.after(chunk), chunk[:0], resume)  #170 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #171 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #171 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #171 (line in Coconut source)
            rest = _coconut.unmatched  #171 (line in Coconut source)
            x = _coconut.unmatched  #171 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #171 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 2)  # type: _coconut_matched_fields  #171 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #171 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_9[0]  #171 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9[1]  #171 (line in Coconut source)
                _coconut_case_match_check_0 = True  #171 (line in Coconut source)
        if _coconut_case_match_check_0:  #171 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #171 (line in Coconut source)
            x = _coconut_match_set_name_x  #171 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #171 (line in Coconut source)
            return _coconut_tail_call_of(_Under)(  #172 (line in Coconut source)
                _put_back(rest),  #173 (line in Coconut source)
                _Then(lambda _: _Return(Right((_before(pos, chunk, rest), x)))))  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #176 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #176 (line in Coconut source)
            _coconut_match_set_name_contexts = _coconut.unmatched  #176 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #176 (line in Coconut source)
            rest = _coconut.unmatched  #176 (line in Coconut source)
            contexts = _coconut.unmatched  #176 (line in Coconut source)
            msg = _coconut.unmatched  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #176 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #176 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #176 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_10[0]  #176 (line in Coconut source)
                _coconut_match_set_name_contexts = _coconut_match_temp_10[1]  #176 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_10[2]  #176 (line in Coconut source)
                _coconut_case_match_check_0 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_0:  #176 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #176 (line in Coconut source)
            contexts = _coconut_match_set_name_contexts  #176 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
            return _coconut_tail_call_of(_Return)(Left(ParseError(contexts, msg, _before(pos, chunk, rest))))  #177 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Partial, 1)[0] or Partial) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Fail, 3)[0] or Fail):  #168 (line in Coconut source)
                _coconut.match_already_handled()  #168 (line in Coconut source)
            else:  #168 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #168 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #168 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Partial, 1)[0] or Partial, _coconut.unhandled_data_type(Done, 2)[0] or Done, _coconut.unhandled_data_type(Fail, 3)[0] or Fail))  #168 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #167 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _put_back(rest: T.Any) -> _C:  #180 (line in Coconut source)
    if rest:  #180 (line in Coconut source)
        return _coconut_tail_call_of(leftover)(rest)  #180 (line in Coconut source)
    return _done  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #180 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _before(pos: Position, chunk: T.Any, rest: T.Any) -> Position:  #183 (line in Coconut source)
    """Where rest starts, if it's the end of chunk, which starts at pos."""  #184 (line in Coconut source)
    return _coconut_tail_call_of(pos.after)(chunk[:max(len(chunk) - len(rest), 0)])  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #183 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _ended(pos: Position, empty: _coconut.typing.Union[str, bytes], result: IResult) -> _C:  #188 (line in Coconut source)
    while True:  #188 (line in Coconut source)
        _coconut_case_match_to_1 = result  #189 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #190 (line in Coconut source)
        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #190 (line in Coconut source)
            _coconut_match_set_name_resume = _coconut.unmatched  #190 (line in Coconut source)
            resume = _coconut.unmatched  #190 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #190 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #190 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_match_temp_11[0]  #190 (line in Coconut source)
                _coconut_case_match_check_1 = True  #190 (line in Coconut source)
        if _coconut_case_match_check_1:  #190 (line in Coconut source)
            resume = _coconut_match_set_name_resume  #190 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #190 (line in Coconut source)
            try:  #191 (line in Coconut source)
                _coconut_tre_check_0 = _ended is _coconut_recursive_func_0  #191 (line in Coconut source)
            except _coconut.NameError:  #191 (line in Coconut source)
                _coconut_tre_check_0 = False  #191 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #191 (line in Coconut source)
                (pos, empty, result,) = (pos, empty, resume(empty),)  #191 (line in Coconut source)
                continue  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                return _coconut_tail_call_of(_ended)(pos, empty, resume(empty))  #191 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #192 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #192 (line in Coconut source)
                rest = _coconut.unmatched  #192 (line in Coconut source)
                x = _coconut.unmatched  #192 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #192 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Done, 'Done', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #192 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_12[0]  #192 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12[1]  #192 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #192 (line in Coconut source)
            if _coconut_case_match_check_1:  #192 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #192 (line in Coconut source)
                return _coconut_tail_call_of(_Under)(_put_back(rest), _Then(lambda _: _Return(Right((pos, x)))))  #193 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #194 (line in Coconut source)
                _coconut_match_set_name_contexts = _coconut.unmatched  #194 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut.unmatched  #194 (line in Coconut source)
                contexts = _coconut.unmatched  #194 (line in Coconut source)
                msg = _coconut.unmatched  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #194 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #194 (line in Coconut source)
                    _coconut_match_set_name_contexts = _coconut_match_temp_13[1]  #194 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_13[2]  #194 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_case_match_check_1:  #194 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #194 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #194 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #194 (line in Coconut source)
                return _coconut_tail_call_of(_Return)(Left(ParseError(contexts, msg, pos)))  #195 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Partial, 1)[0] or Partial) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Fail, 3)[0] or Fail):  #189 (line in Coconut source)
                    _coconut.match_already_handled()  #189 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #189 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #189 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Partial, 1)[0] or Partial, _coconut.unhandled_data_type(Done, 2)[0] or Done, _coconut.unhandled_data_type(Fail, 3)[0] or Fail))  #189 (line in Coconut source)
        return None  #188 (line in Coconut source)
_coconut_recursive_func_0 = _ended  #188 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #188 (line in Coconut source)


__all__ = [  #198 (line in Coconut source)
    "Position",  #199 (line in Coconut source)
    "PositionRange",  #200 (line in Coconut source)
    "ParseError",  #201 (line in Coconut source)
    "sinkParser",  #202 (line in Coconut source)
    "sinkParserEither",  #203 (line in Coconut source)
    "conduitParser",  #204 (line in Coconut source)
    "conduitParserEither"]  #205 (line in Coconut source)
