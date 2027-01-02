#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd60304f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Parsec/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Parsec: parsers of the values in .cabal files. They're
Text.Parsec's parsers of a str, which also know which version of the format a
file is in, and can warn.

    simpleParsec(Version, "1.2.3")  # Just(mkVersion([1, 2, 3]))

A type says how it's read with a static method __parsec__, which returns a
parser.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Data.Char import isAlpha  #14 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #14 (line in Coconut source)
from prelude.Data.Char import isDigit  #14 (line in Coconut source)
from prelude.Data.Either import either  #15 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #16 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #17 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import cabalSpecLatest  #17 (line in Coconut source)
from prelude.Distribution.Parsec.Error import PError  #18 (line in Coconut source)
from prelude.Distribution.Parsec.Error import PErrorWithSource  #18 (line in Coconut source)
from prelude.Distribution.Parsec.Error import showPError  #18 (line in Coconut source)
from prelude.Distribution.Parsec.Error import showPErrorWithSource  #18 (line in Coconut source)
from prelude.Distribution.Parsec.Position import Position  #24 (line in Coconut source)
from prelude.Distribution.Parsec.Position import incPos  #24 (line in Coconut source)
from prelude.Distribution.Parsec.Position import retPos  #24 (line in Coconut source)
from prelude.Distribution.Parsec.Position import showPos  #24 (line in Coconut source)
from prelude.Distribution.Parsec.Position import zeroPos  #24 (line in Coconut source)
from prelude.Distribution.Parsec.Source import PKnownSource  #31 (line in Coconut source)
from prelude.Distribution.Parsec.Source import PSource  #31 (line in Coconut source)
from prelude.Distribution.Parsec.Source import PUnknownSource  #31 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTBoolCase  #32 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTDoubleDash  #32 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarnType  #32 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarning  #32 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarningWithSource  #32 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import showPWarning  #32 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import showPWarningWithSource  #32 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #41 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #41 (line in Coconut source)
from prelude.Text.Parsec import between  #41 (line in Coconut source)
from prelude.Text.Parsec import char  #41 (line in Coconut source)
from prelude.Text.Parsec import eof  #41 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #41 (line in Coconut source)
from prelude.Text.Parsec import getState  #41 (line in Coconut source)
from prelude.Text.Parsec import label  #41 (line in Coconut source)
from prelude.Text.Parsec import many  #41 (line in Coconut source)
from prelude.Text.Parsec import many1  #41 (line in Coconut source)
from prelude.Text.Parsec import modifyState  #41 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  #41 (line in Coconut source)
from prelude.Text.Parsec import option  #41 (line in Coconut source)
from prelude.Text.Parsec import runParser  #41 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #41 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #41 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  #41 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy  #41 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy1  #41 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  #41 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  #41 (line in Coconut source)
from prelude.Text.Parsec import spaces  #41 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #41 (line in Coconut source)
from prelude.Text.Parsec import _matching  #41 (line in Coconut source)
from prelude.Text.Parsec import try_ as attempt  #67 (line in Coconut source)
from prelude.Text.Parsec.Token import _string_escape  #68 (line in Coconut source)
from prelude.Text.Parsec.Token import _string_letter  #68 (line in Coconut source)
from prelude.base.classes import pure  #69 (line in Coconut source)
from prelude.base.instances import defines  #70 (line in Coconut source)
from prelude.base.instances import instance  #70 (line in Coconut source)
from prelude.base.instances import method  #70 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #71 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #71 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #71 (line in Coconut source)
from prelude.base.types import Either  #72 (line in Coconut source)
from prelude.base.types import Just  #72 (line in Coconut source)
from prelude.base.types import Left  #72 (line in Coconut source)
from prelude.base.types import Maybe  #72 (line in Coconut source)
from prelude.base.types import Right  #72 (line in Coconut source)
from prelude.base.types import Unit  #72 (line in Coconut source)
from prelude.base.types import nothing  #72 (line in Coconut source)
from prelude.typevars import TypeForm  #73 (line in Coconut source)
from prelude.util import unalias  #74 (line in Coconut source)

#: a parser that knows the version of the format, and can warn
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    ParsecParser = _coconut.TypeAliasType("ParsecParser", 'Parsec[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    ParsecParser = _coconut_type_alias('ParsecParser', 'Parsec[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #77 (line in Coconut source)



class _Context(_coconut.NamedTuple("_Context", [("version", 'CabalSpecVersion'), ("warnings", '_coconut.typing.Sequence[PWarning]')])):  #80 (line in Coconut source)
    """
    The state of a ParsecParser: the version of the format, and the warnings
    so far, of which the last one comes first.
    """  #84 (line in Coconut source)


    #: askCabalSpecVersion :: CabalParsing m => m CabalSpecVersion
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('version', 'warnings')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        version: CabalSpecVersion  #80 (line in Coconut source)
        warnings: _coconut.typing.Sequence[PWarning]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, warnings,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'warnings'))  #80 (line in Coconut source)

askCabalSpecVersion: ParsecParser[CabalSpecVersion] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.version) if TYPE_CHECKING else _coconut.operator.attrgetter("version")))  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def parsecWarning(kind: PWarnType, message: str) -> ParsecParser[Unit]:  #91 (line in Coconut source)
    """
    parsecWarning :: CabalParsing m => PWarnType -> String -> m ()
    -- warns about the place that the parser is at
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getPosition,  #96 (line in Coconut source)
        (lambda pos: modifyState(_coconut_partial(_warn,  #97 (line in Coconut source)
            PWarning(kind, Position(sourceLine(pos), sourceColumn(pos)), message)))))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecWarning)  #91 (line in Coconut source)


def _warn(warning: PWarning, context: _Context) -> _Context:  #103 (line in Coconut source)
    return _Context(context.version, [warning, *context.warnings])  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warn)  #103 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def bind(p: ParsecParser[_coconut_typevar_A_1], func: _coconut.typing.Callable[[_coconut_typevar_A_1], ParsecParser[_coconut_typevar_B_0]]) -> ParsecParser[_coconut_typevar_B_0]:  #107 (line in Coconut source)
    """
    (>>=) :: m a -> (a -> m b) -> m b
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(func)  #111 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind)  #107 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def parsec(tp: TypeForm[_coconut_typevar_A_2]) -> ParsecParser[_coconut_typevar_A_2]:  #117 (line in Coconut source)
    """
    parsec :: (Parsec a, CabalParsing m) => m a
    """  #120 (line in Coconut source)
    known = T.cast(T.Any, unalias(tp))  #121 (line in Coconut source)
    if not (defines)(known, "__parsec__"):  #122 (line in Coconut source)
        raise TypeError(f"no __parsec__ for {known!r}")  #123 (line in Coconut source)
    return _coconut_tail_call_of(method(known, "__parsec__"))()  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsec)  #117 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def lexemeParsec(tp: TypeForm[_coconut_typevar_A_3]) -> ParsecParser[_coconut_typevar_A_3]:  #127 (line in Coconut source)
    """
    lexemeParsec :: (CabalParsing m, Parsec a) => m a
    -- with any white space that follows
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))(parsec(tp), spaces)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexemeParsec)  #127 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def runParsecParser_(  #135 (line in Coconut source)
    version: CabalSpecVersion,  #136 (line in Coconut source)
    parser: ParsecParser[_coconut_typevar_A_4],  #137 (line in Coconut source)
    name: str,  #138 (line in Coconut source)
    inp: str  #139 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_A_4]:  #140 (line in Coconut source)
    """
    runParsecParser' :: CabalSpecVersion -> ParsecParser a -> FilePath
        -> FieldLineStream -> Either ParseError a
    -- reads all of the input
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(runParser)((_coconut_op_U3c_U2a)(parser, eof), _Context(version, []), name, inp)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParsecParser_)  #135 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def runParsecParser(  #149 (line in Coconut source)
    parser: ParsecParser[_coconut_typevar_A_5],  #150 (line in Coconut source)
    name: str,  #151 (line in Coconut source)
    inp: str  #152 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_A_5]:  #153 (line in Coconut source)
    """
    runParsecParser :: ParsecParser a -> FilePath -> FieldLineStream
        -> Either ParseError a
    -- with the newest version of the format
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(runParsecParser_)(cabalSpecLatest, parser, name, inp)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParsecParser)  #149 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def _toMaybe(result: Either[T.Any, _coconut_typevar_A_6]) -> Maybe[_coconut_typevar_A_6]:  #162 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, result)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_toMaybe)  #162 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def simpleParsec_(version: CabalSpecVersion, tp: TypeForm[_coconut_typevar_A_7], s: str) -> Maybe[_coconut_typevar_A_7]:  #166 (line in Coconut source)
    """
    simpleParsec' :: Parsec a => CabalSpecVersion -> String -> Maybe a
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_toMaybe)(runParsecParser_(version, lexemeParsec(tp), "<simpleParsec>", s))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleParsec_)  #166 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def simpleParsec(tp: TypeForm[_coconut_typevar_A_8], s: str) -> Maybe[_coconut_typevar_A_8]:  #173 (line in Coconut source)
    """
    simpleParsec :: Parsec a => String -> Maybe a
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(simpleParsec_)(cabalSpecLatest, tp, s)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleParsec)  #173 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def simpleParsecW_(version: CabalSpecVersion, tp: TypeForm[_coconut_typevar_A_9], s: str) -> Maybe[_coconut_typevar_A_9]:  #180 (line in Coconut source)
    """
    simpleParsecW' :: Parsec a => CabalSpecVersion -> String -> Maybe a
    -- Nothing if there are warnings, too
    """  #184 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_refs_0):  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #186 (line in Coconut source)
        else:  #185 (line in Coconut source)
            try: x = _coconut_lambda_refs_0()[0]()  #185 (line in Coconut source)
            except _coconut.NameError: pass  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_lambda_0 = (lambda end: ((x, end.warnings)))  #186 (line in Coconut source)
        else:  #186 (line in Coconut source)
            def _coconut_lambda_0(end):  #186 (line in Coconut source)
                return (x, end.warnings)  #186 (line in Coconut source)

        return _coconut_lambda_0  #186 (line in Coconut source)
    both = (bind)(lexemeParsec(tp),  #185 (line in Coconut source)
        (lambda x: getState.__fmap__(((lambda end: ((x, end.warnings))) if TYPE_CHECKING else _coconut_lambda_builder_0(TYPE_CHECKING or (lambda: (lambda: x, )))))))  #186 (line in Coconut source)
    _coconut_case_match_to_0 = _toMaybe(runParsecParser_(version, both, "<simpleParsec>", s))  #188 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #189 (line in Coconut source)
        _coconut_match_set_name_warnings = _coconut.unmatched  #189 (line in Coconut source)
        x = _coconut.unmatched  #189 (line in Coconut source)
        warnings = _coconut.unmatched  #189 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #189 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #189 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #189 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #189 (line in Coconut source)
                _coconut_match_set_name_warnings = _coconut_match_temp_1[1]  #189 (line in Coconut source)
                _coconut_case_match_check_0 = True  #189 (line in Coconut source)
    if _coconut_case_match_check_0:  #189 (line in Coconut source)
        x = _coconut_match_set_name_x  #189 (line in Coconut source)
        warnings = _coconut_match_set_name_warnings  #189 (line in Coconut source)
    if _coconut_case_match_check_0 and not (not warnings):  #189 (line in Coconut source)
        _coconut_case_match_check_0 = False  #189 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #189 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, warnings))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            assert not warnings  #189 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #190 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #191 (line in Coconut source)
        return nothing  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleParsecW_)  #180 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def explicitEitherParsec_(  #195 (line in Coconut source)
    version: CabalSpecVersion,  #196 (line in Coconut source)
    parser: ParsecParser[_coconut_typevar_A_10],  #197 (line in Coconut source)
    s: str  #198 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_10]:  #199 (line in Coconut source)
    """
    explicitEitherParsec' :: CabalSpecVersion -> ParsecParser a -> String
        -> Either String a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #204 (line in Coconut source)
        lambda err: Left(str(err)),  #205 (line in Coconut source)
        Right,  #206 (line in Coconut source)
        runParsecParser_(version, (_coconut_op_U3c_U2a)(parser, spaces), "<eitherParsec>", s))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitEitherParsec_)  #195 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def explicitEitherParsec(parser: ParsecParser[_coconut_typevar_A_11], s: str) -> Either[str, _coconut_typevar_A_11]:  #211 (line in Coconut source)
    """
    explicitEitherParsec :: ParsecParser a -> String -> Either String a
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(explicitEitherParsec_)(cabalSpecLatest, parser, s)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitEitherParsec)  #211 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def eitherParsec(tp: TypeForm[_coconut_typevar_A_12], s: str) -> Either[str, _coconut_typevar_A_12]:  #218 (line in Coconut source)
    """
    eitherParsec :: Parsec a => String -> Either String a
    -- the error, if it can't be read
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(explicitEitherParsec)(parsec(tp), s)  #223 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherParsec)  #218 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def munch1(pred: _coconut.typing.Callable[[str], bool]) -> ParsecParser[str]:  #229 (line in Coconut source)
    """
    munch1 :: CharParsing m => (Char -> Bool) -> m String
    -- as many characters as satisfy pred, and at least one
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(many1(satisfy(pred)).__fmap__)("".join)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(munch1)  #229 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def _bool(word: str) -> ParsecParser[bool]:  #237 (line in Coconut source)

        if (word == "True" or word == "False"):  #239 (line in Coconut source)
            _coconut_case_word_0 = word  #239 (line in Coconut source)
            return pure(_coconut_case_word_0 == "True")  #239 (line in Coconut source)
        if word.lower() in ("true", "false"):  #240 (line in Coconut source)
            return ((_coconut_op_U2a_U3e)(parsecWarning(  #241 (line in Coconut source)
                    PWTBoolCase(),  #242 (line in Coconut source)
                    "Boolean values are case sensitive, use 'True' or 'False'."),  #243 (line in Coconut source)
                pure(word.lower() == "true")))  #245 (line in Coconut source)
        return unexpected(f"Not a boolean: {word}")  #247 (line in Coconut source)


else:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    @_coconut_match_params('0 word', {"word": 'str', "return": 'ParsecParser[bool]'})  #237 (line in Coconut source)
    def _bool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #237 (line in Coconut source)
        if not _coconut_match_check_0:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("word" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("word")  #239 (line in Coconut source)
                _coconut_match_set_name_word = _coconut_match_temp_2  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_match_check_0:  #239 (line in Coconut source)
                _coconut_match_check_0 = False  #239 (line in Coconut source)
                if not _coconut_match_check_0:  #239 (line in Coconut source)
                    if _coconut_match_temp_2 == "True":  #239 (line in Coconut source)
                        _coconut_match_check_0 = True  #239 (line in Coconut source)

                if not _coconut_match_check_0:  #239 (line in Coconut source)
                    if _coconut_match_temp_2 == "False":  #239 (line in Coconut source)
                        _coconut_match_check_0 = True  #239 (line in Coconut source)

            if _coconut_match_check_0:  #239 (line in Coconut source)
                word = _coconut_match_set_name_word  #239 (line in Coconut source)

                return _coconut_tail_call_of(pure)(word == "True")  #239 (line in Coconut source)

        if not _coconut_match_check_0:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("word" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("word")  #240 (line in Coconut source)
                _coconut_match_set_name_word = _coconut_match_temp_3  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_0 = True  #240 (line in Coconut source)
            if _coconut_match_check_0:  #240 (line in Coconut source)
                word = _coconut_match_set_name_word  #240 (line in Coconut source)
                if word.lower() in ("true", "false"):  #240 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(parsecWarning(  #241 (line in Coconut source)
                            PWTBoolCase(),  #242 (line in Coconut source)
                            "Boolean values are case sensitive, use 'True' or 'False'."),  #243 (line in Coconut source)
                        pure(word.lower() == "true"))  #245 (line in Coconut source)
                else:  #240 (line in Coconut source)
                    _coconut_match_check_0 = False  #240 (line in Coconut source)

        if not _coconut_match_check_0:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("word" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("word")  #247 (line in Coconut source)
                _coconut_match_set_name_word = _coconut_match_temp_4  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_0 = True  #247 (line in Coconut source)
            if _coconut_match_check_0:  #247 (line in Coconut source)
                word = _coconut_match_set_name_word  #247 (line in Coconut source)

                return _coconut_tail_call_of(unexpected)(f"Not a boolean: {word}")  #247 (line in Coconut source)



        if _coconut_match_check_0 is False:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bool', _coconut_match_args, _coconut_match_kwargs)  #237 (line in Coconut source)




@instance(bool)  #250 (line in Coconut source)
class _ParsecBool():  #251 (line in Coconut source)
    @staticmethod  #252 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def __parsec__() -> ParsecParser[bool]:  #253 (line in Coconut source)
        return _coconut_tail_call_of((bind))(munch1(isAlpha), _bool)  #253 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #253 (line in Coconut source)

def _letters(chars: _coconut.typing.Sequence[Maybe[str]]) -> str:  #256 (line in Coconut source)
    return "".join(catMaybes(chars))  #256 (line in Coconut source)


#: parsecHaskellString :: CabalParsing m => m String
#: -- a string as in Haskell, with quotes and escapes (the first alternative is
#: --  only there because it's much faster)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_letters)  #256 (line in Coconut source)


parsecHaskellString: ParsecParser[str] = ((_coconut_op_U3c_U7c_U3e)(  #262 (line in Coconut source)
    _matching(r'"[^"\\\x00-\x1a]*"', "string").__fmap__(_coconut.operator.itemgetter((_coconut.slice(1, -1)))),  #263 (line in Coconut source)
    label(  #264 (line in Coconut source)
        between(  #265 (line in Coconut source)
            char('"'),  #266 (line in Coconut source)
            label(char('"'), "end of string"),  #267 (line in Coconut source)
            many(  #268 (line in Coconut source)
                label((_coconut_op_U3c_U7c_U3e)(  #269 (line in Coconut source)
                    _string_letter.__fmap__(Just), _string_escape), "string character"))  #270 (line in Coconut source)
        ).__fmap__(_letters),  #273 (line in Coconut source)
        "string")))  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


if TYPE_CHECKING:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    def _checkNotDoubleDash(token: str) -> ParsecParser[str]:  #279 (line in Coconut source)

        if token == "--":  #281 (line in Coconut source)
            return ((_coconut_op_U2a_U3e)(parsecWarning(  #282 (line in Coconut source)
                    PWTDoubleDash(),  #283 (line in Coconut source)
                    "Double-dash token found. "  #284 (line in Coconut source)
                    + "Note: there are no end-of-line comments in .cabal files, only whole line comments. "  #285 (line in Coconut source)
                    + 'Use "--" (quoted double dash) to silence this warning, if you actually want -- token'),  #286 (line in Coconut source)
                pure("--")))  #288 (line in Coconut source)
        return pure(token)  #290 (line in Coconut source)


#: parsecToken :: CabalParsing m => m String
#: -- a string, or anything up to white space or a comma
else:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'ParsecParser[str]'})  #279 (line in Coconut source)
    def _checkNotDoubleDash(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        if not _coconut_match_check_1:  #281 (line in Coconut source)
            if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                if _coconut_match_args[0] == "--":  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_1 = True  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U2a_U3e))(parsecWarning(  #282 (line in Coconut source)
                        PWTDoubleDash(),  #283 (line in Coconut source)
                        "Double-dash token found. "  #284 (line in Coconut source)
                        + "Note: there are no end-of-line comments in .cabal files, only whole line comments. "  #285 (line in Coconut source)
                        + 'Use "--" (quoted double dash) to silence this warning, if you actually want -- token'),  #286 (line in Coconut source)
                    pure("--"))  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #290 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #290 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_5  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_1 = True  #290 (line in Coconut source)
            if _coconut_match_check_1:  #290 (line in Coconut source)
                token = _coconut_match_set_name_token  #290 (line in Coconut source)

                return _coconut_tail_call_of(pure)(token)  #290 (line in Coconut source)





        if _coconut_match_check_1 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checkNotDoubleDash', _coconut_match_args, _coconut_match_kwargs)  #279 (line in Coconut source)




parsecToken: ParsecParser[str] = (_coconut_op_U3c_U7c_U3e)(parsecHaskellString,  #295 (line in Coconut source)
    ((bind)(_matching(r"[^\s,]+", "identifier"), _checkNotDoubleDash)))  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)

#: parsecToken' :: CabalParsing m => m String
#: -- a string, or anything up to white space
parsecToken_: ParsecParser[str] = (_coconut_op_U3c_U7c_U3e)(parsecHaskellString,  #301 (line in Coconut source)
    ((bind)(_matching(r"\S+", "token"), _checkNotDoubleDash)))  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)

#: parsecFilePath :: CabalParsing m => m FilePath
parsecFilePath = parsecToken  #306 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _component(chars: str) -> ParsecParser[str]:  #309 (line in Coconut source)
    if all(map(isDigit, chars)):  #310 (line in Coconut source)
        return _coconut_tail_call_of(unexpected)("all digit component")  #310 (line in Coconut source)
    return _coconut_tail_call_of(pure)(chars)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_component)  #309 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #313 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def parsecStandard(tp: TypeForm[_coconut_typevar_A_13], func: _coconut.typing.Callable[[_coconut_typevar_A_13, str], _coconut_typevar_B_1]) -> ParsecParser[_coconut_typevar_B_1]:  #313 (line in Coconut source)
    """
    parsecStandard :: (CabalParsing m, Parsec ver) => (ver -> String -> a) -> m a
    -- a name and what comes after its last hyphen, as in exitcode-stdio-1.0
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of((bind))(many1(attempt((_coconut_op_U3c_U2a)(((bind)(munch1(isAlphaNum), _component)), char("-")))),  #318 (line in Coconut source)
        (lambda parts: parsec(tp).__fmap__(lambda x: func(x, "-".join(parts).lower()))))  #319 (line in Coconut source)


# Lists:

#: a comma, with any white space that follows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecStandard)  #313 (line in Coconut source)


_comma: ParsecParser[Unit] = label((_coconut_op_U2a_U3e)(char(","), spaces), "comma")  #326 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def parsecCommaNonEmpty(p: ParsecParser[_coconut_typevar_A_14]) -> ParsecParser[T.List[_coconut_typevar_A_14]]:  #329 (line in Coconut source)
    """
    parsecCommaNonEmpty :: CabalParsing m => m a -> m (NonEmpty a)
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1)((_coconut_op_U3c_U2a)(p, spaces), _comma)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecCommaNonEmpty)  #329 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def parsecCommaList(p: ParsecParser[_coconut_typevar_A_15]) -> ParsecParser[T.List[_coconut_typevar_A_15]]:  #336 (line in Coconut source)
    """
    parsecCommaList :: CabalParsing m => m a -> m [a]
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(sepBy)((_coconut_op_U3c_U2a)(p, spaces), _comma)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecCommaList)  #336 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def parsecLeadingCommaNonEmpty(p: ParsecParser[_coconut_typevar_A_16]) -> ParsecParser[T.List[_coconut_typevar_A_16]]:  #343 (line in Coconut source)
    """
    parsecLeadingCommaNonEmpty :: CabalParsing m => m a -> m (NonEmpty a)
    -- with a comma before the first or after the last, but not both
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of((bind))(optionMaybe(_comma),  #348 (line in Coconut source)
        (lambda leading: (sepBy1 if leading else sepEndBy1)((_coconut_op_U3c_U2a)(p, spaces), _comma)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecLeadingCommaNonEmpty)  #343 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def parsecLeadingCommaList(p: ParsecParser[_coconut_typevar_A_17]) -> ParsecParser[T.List[_coconut_typevar_A_17]]:  #353 (line in Coconut source)
    """
    parsecLeadingCommaList :: CabalParsing m => m a -> m [a]
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of((bind))(optionMaybe(_comma),  #357 (line in Coconut source)
        (lambda leading: (sepBy1 if leading else sepEndBy)((_coconut_op_U3c_U2a)(p, spaces), _comma)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecLeadingCommaList)  #353 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def parsecOptCommaList(p: ParsecParser[_coconut_typevar_A_18]) -> ParsecParser[T.List[_coconut_typevar_A_18]]:  #362 (line in Coconut source)
    """
    parsecOptCommaList :: CabalParsing m => m a -> m [a]
    -- with or without commas, for each of them
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(sepBy)((_coconut_op_U3c_U2a)(p, spaces), optionMaybe((_coconut_op_U2a_U3e)(char(","), spaces)))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecOptCommaList)  #362 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  # what comes after the first of a list decides whether it has commas  #371 (line in Coconut source)
def _rest(p: ParsecParser[_coconut_typevar_A_19], first: _coconut_typevar_A_19) -> ParsecParser[T.List[_coconut_typevar_A_19]]:  #370 (line in Coconut source)

    return _coconut_tail_call_of((bind))(optionMaybe(_comma),  #372 (line in Coconut source)
        (lambda comma: (sepEndBy(p, _comma) if comma else many(p)).__fmap__(lambda xs: [first, *xs])))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #370 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def parsecLeadingOptCommaList(p: ParsecParser[_coconut_typevar_A_20]) -> ParsecParser[T.List[_coconut_typevar_A_20]]:  #377 (line in Coconut source)
    """
    parsecLeadingOptCommaList :: CabalParsing m => m a -> m [a]
    -- with commas everywhere (and maybe one before or after all), or nowhere
    """  #381 (line in Coconut source)
    _coconut_where_item_0 = (_coconut_op_U3c_U2a)(p, spaces)  #387 (line in Coconut source)


    return _coconut_tail_call_of((bind))(optionMaybe(_comma),  #382 (line in Coconut source)
        (lambda leading: (  #383 (line in Coconut source)
            sepBy1(_coconut_where_item_0, _comma) if leading else option([], (bind)(_coconut_where_item_0, _coconut_partial(_rest, _coconut_where_item_0))))))  #384 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecLeadingOptCommaList)  #377 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def parsecQuoted(p: ParsecParser[_coconut_typevar_A_21]) -> ParsecParser[_coconut_typevar_A_21]:  #390 (line in Coconut source)
    """
    parsecQuoted :: CabalParsing m => m a -> m a
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(between)(char('"'), char('"'), p)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecQuoted)  #390 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def parsecMaybeQuoted(p: ParsecParser[_coconut_typevar_A_22]) -> ParsecParser[_coconut_typevar_A_22]:  #397 (line in Coconut source)
    """
    parsecMaybeQuoted :: CabalParsing m => m a -> m a
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(parsecQuoted(p), p)  #401 (line in Coconut source)


# Names of packages and components: letters and digits, with hyphens between
# parts of which none is a number.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsecMaybeQuoted)  #397 (line in Coconut source)


_name_char: ParsecParser[str] = satisfy(lambda c: isAlphaNum(c) or c == "-")  #407 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #407 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def _name(acc: str, number: bool) -> ParsecParser[str]:  #410 (line in Coconut source)
    # number is whether the part that's being read has no letter yet
    if number:  #412 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_name_char, _coconut_partial(_name_after, acc, number))  #412 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(((bind)(_name_char, _coconut_partial(_name_after, acc, number))), pure(acc))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #410 (line in Coconut source)


if TYPE_CHECKING:  #417 (line in Coconut source)
    @_coconut_tco  #417 (line in Coconut source)
    def _name_after(acc: str, number: bool, c: str) -> ParsecParser[str]:  #417 (line in Coconut source)

        if _coconut.isinstance(number, _coconut.bool) and number is True and c == "-":  #419 (line in Coconut source)
            return unexpected(f"Empty component, after {acc}")  #419 (line in Coconut source)
        if c == "-":  #420 (line in Coconut source)
            return _name(acc + "-", True)  #420 (line in Coconut source)
        return _name(acc + c, number and isDigit(c))  #421 (line in Coconut source)


#: parsecUnqualComponentName :: CabalParsing m => m String
else:  #417 (line in Coconut source)
    @_coconut_tco  #417 (line in Coconut source)
    @_coconut_match_params('0 acc, number, c', {"acc": 'str', "number": 'bool', "c": 'str', "return": 'ParsecParser[str]'})  #417 (line in Coconut source)
    def _name_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #417 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #417 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #417 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #417 (line in Coconut source)
        if not _coconut_match_check_2:  #419 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acc" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                if (_coconut_match_args[1] == True) and (_coconut_match_args[2] == "-"):  #419 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_args[0]  #419 (line in Coconut source)
                    if not _coconut_match_kwargs:  #419 (line in Coconut source)
                        _coconut_match_check_2 = True  #419 (line in Coconut source)
            if _coconut_match_check_2:  #419 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #419 (line in Coconut source)

                return _coconut_tail_call_of(unexpected)(f"Empty component, after {acc}")  #419 (line in Coconut source)

        if not _coconut_match_check_2:  #420 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acc" not in _coconut_match_kwargs):  #420 (line in Coconut source)
                if _coconut_match_args[2] == "-":  #420 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_args[0]  #420 (line in Coconut source)
                    if not _coconut_match_kwargs:  #420 (line in Coconut source)
                        _coconut_match_check_2 = True  #420 (line in Coconut source)
            if _coconut_match_check_2:  #420 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #420 (line in Coconut source)

                return _coconut_tail_call_of(_name)(acc + "-", True)  #420 (line in Coconut source)

        if not _coconut_match_check_2:  #421 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #421 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #421 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #421 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_6  #421 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_temp_7  #421 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_8  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_2 = True  #421 (line in Coconut source)
            if _coconut_match_check_2:  #421 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #421 (line in Coconut source)
                number = _coconut_match_set_name_number  #421 (line in Coconut source)
                c = _coconut_match_set_name_c  #421 (line in Coconut source)

                return _coconut_tail_call_of(_name)(acc + c, number and isDigit(c))  #421 (line in Coconut source)




        if _coconut_match_check_2 is False:  #417 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_after', _coconut_match_args, _coconut_match_kwargs)  #417 (line in Coconut source)




parsecUnqualComponentName: ParsecParser[str] = ((_coconut_op_U3c_U7c_U3e)(  #425 (line in Coconut source)
    # (the whole name at once, when it's all ASCII, and then whatever is wrong)
    _matching(  #427 (line in Coconut source)
        r"(?:[0-9]*[A-Za-z][A-Za-z0-9]*)(?:-[0-9]*[A-Za-z][A-Za-z0-9]*)*(?![\w-]|[^\x00-\x7f])"),  #428 (line in Coconut source)
    _name("", True)))  #430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #425 (line in Coconut source)


__all__ = [  #434 (line in Coconut source)
    "parsec",  #435 (line in Coconut source)
    "ParsecParser",  #436 (line in Coconut source)
    "runParsecParser",  #437 (line in Coconut source)
    "runParsecParser_",  #438 (line in Coconut source)
    "simpleParsec",  #439 (line in Coconut source)
    "simpleParsec_",  #440 (line in Coconut source)
    "simpleParsecW_",  #441 (line in Coconut source)
    "lexemeParsec",  #442 (line in Coconut source)
    "eitherParsec",  #443 (line in Coconut source)
    "explicitEitherParsec",  #444 (line in Coconut source)
    "explicitEitherParsec_",  #445 (line in Coconut source)
    "askCabalSpecVersion",  #446 (line in Coconut source)
    "parsecWarning",  #447 (line in Coconut source)
    "parsecHaskellString",  #448 (line in Coconut source)
    "munch1",  #449 (line in Coconut source)
    "PWarnType",  #450 (line in Coconut source)
    "PWarning",  #451 (line in Coconut source)
    "PWarningWithSource",  #452 (line in Coconut source)
    "PSource",  #453 (line in Coconut source)
    "PKnownSource",  #454 (line in Coconut source)
    "PUnknownSource",  #455 (line in Coconut source)
    "showPWarning",  #456 (line in Coconut source)
    "showPWarningWithSource",  #457 (line in Coconut source)
    "PError",  #458 (line in Coconut source)
    "PErrorWithSource",  #459 (line in Coconut source)
    "showPError",  #460 (line in Coconut source)
    "showPErrorWithSource",  #461 (line in Coconut source)
    "Position",  #462 (line in Coconut source)
    "incPos",  #463 (line in Coconut source)
    "retPos",  #464 (line in Coconut source)
    "showPos",  #465 (line in Coconut source)
    "zeroPos",  #466 (line in Coconut source)
    "parsecToken",  #467 (line in Coconut source)
    "parsecToken_",  #468 (line in Coconut source)
    "parsecFilePath",  #469 (line in Coconut source)
    "parsecQuoted",  #470 (line in Coconut source)
    "parsecMaybeQuoted",  #471 (line in Coconut source)
    "parsecCommaList",  #472 (line in Coconut source)
    "parsecCommaNonEmpty",  #473 (line in Coconut source)
    "parsecLeadingCommaList",  #474 (line in Coconut source)
    "parsecLeadingCommaNonEmpty",  #475 (line in Coconut source)
    "parsecOptCommaList",  #476 (line in Coconut source)
    "parsecLeadingOptCommaList",  #477 (line in Coconut source)
    "parsecStandard",  #478 (line in Coconut source)
    "parsecUnqualComponentName"]  #479 (line in Coconut source)
