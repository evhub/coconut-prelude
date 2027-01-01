#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf1ed4bff

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.LaTeX.Base.Parser (the HaTeX package): reads LaTeX.

    parseLaTeX(r"\emph{Hi}%")
    # Right(x=TeXSeq(first=TeXComm(name='emph', args=(FixArg(arg=TeXRaw(text='Hi')),)), rest=TeXComment(text='')))

LaTeX can change its own syntax, so this is only what it usually means: a
command's arguments are all of the brackets and braces right after it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import alt  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import seqM  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #17 (line in Coconut source)
from prelude.Text.Parsec import Message  #18 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #18 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #18 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #18 (line in Coconut source)
from prelude.Text.Parsec import count  #18 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #18 (line in Coconut source)
from prelude.Text.Parsec import char  #18 (line in Coconut source)
from prelude.Text.Parsec import choice  #18 (line in Coconut source)
from prelude.Text.Parsec import digit  #18 (line in Coconut source)
from prelude.Text.Parsec import eof  #18 (line in Coconut source)
from prelude.Text.Parsec import errorMessages  #18 (line in Coconut source)
from prelude.Text.Parsec import errorPos  #18 (line in Coconut source)
from prelude.Text.Parsec import getState  #18 (line in Coconut source)
from prelude.Text.Parsec import label  #18 (line in Coconut source)
from prelude.Text.Parsec import lazy  #18 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #18 (line in Coconut source)
from prelude.Text.Parsec import many  #18 (line in Coconut source)
from prelude.Text.Parsec import many1  #18 (line in Coconut source)
from prelude.Text.Parsec import manyTill  #18 (line in Coconut source)
from prelude.Text.Parsec import messageString  #18 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #18 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #18 (line in Coconut source)
from prelude.Text.Parsec import option  #18 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  #18 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #18 (line in Coconut source)
from prelude.Text.Parsec import runParser  #18 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #18 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  #18 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  #18 (line in Coconut source)
from prelude.Text.Parsec import sourceName  #18 (line in Coconut source)
from prelude.Text.Parsec import spaces  #18 (line in Coconut source)
from prelude.Text.Parsec import string  #18 (line in Coconut source)
from prelude.Text.Parsec import try_  #18 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Base.Internal")  # NOQA (all of LaTeX's syntax)  #53 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import *  # NOQA (all of LaTeX's syntax)  #53 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of LaTeX's syntax)  #53 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import readFileTex  #54 (line in Coconut source)


class ParserConf(_coconut.NamedTuple("ParserConf", [("verbatimEnvironments", '_coconut.typing.Sequence[str]')])):  #57 (line in Coconut source)
    """
    newtype ParserConf = ParserConf {verbatimEnvironments :: [String]}
    -- the environments whose insides aren't LaTeX
    """  #61 (line in Coconut source)


    #: defaultParserConf :: ParserConf
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('verbatimEnvironments',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        verbatimEnvironments: _coconut.typing.Sequence[str]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (verbatimEnvironments,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('verbatimEnvironments',))  #57 (line in Coconut source)

defaultParserConf = ParserConf(["verbatim",])  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def parseLaTeX(text: str) -> Either[ParseError, LaTeX]:  #68 (line in Coconut source)
    """
    parseLaTeX :: Text -> Either ParseError LaTeX
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(parseLaTeXWith)(defaultParserConf, text)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLaTeX)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def parseLaTeXWith(conf: ParserConf, text: str) -> Either[ParseError, LaTeX]:  #75 (line in Coconut source)
    """
    parseLaTeXWith :: ParserConf -> Text -> Either ParseError LaTeX
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(latexParser, conf, "parseLaTeX input", text)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLaTeXWith)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def parseLaTeXFile(path: str) -> IO[Either[ParseError, LaTeX]]:  #82 (line in Coconut source)
    """
    parseLaTeXFile :: FilePath -> IO (Either ParseError LaTeX)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(parseLaTeXFileWith)(defaultParserConf, path)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLaTeXFile)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def parseLaTeXFileWith(  #89 (line in Coconut source)
    conf: ParserConf,  #90 (line in Coconut source)
    path: str  #91 (line in Coconut source)
    ) -> IO[Either[ParseError, LaTeX]]:  #92 (line in Coconut source)
    """
    parseLaTeXFileWith :: ParserConf -> FilePath -> IO (Either ParseError LaTeX)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(runParser, latexParser, conf, path), readFileTex(path))  #96 (line in Coconut source)


# The parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLaTeXFileWith)  #89 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _joining(p: Parsec[_coconut.typing.Sequence[LaTeX]]) -> Parsec[LaTeX]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(joined, p)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joining)  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _blocks_till(end: Parsec[T.Any]) -> Parsec[LaTeX]:  #105 (line in Coconut source)
    return _coconut_tail_call_of(_joining)(  #105 (line in Coconut source)
        manyTill(latexBlockParser, end))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks_till)  #105 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _chars(p: Parsec[_coconut.typing.Sequence[str]]) -> Parsec[str]:  #110 (line in Coconut source)
    return _coconut_tail_call_of(fmap)("".join, p)  #110 (line in Coconut source)


#: characters that can't be in plain text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chars)  #110 (line in Coconut source)


_NOT_TEXT = r"$%\{]}"  #114 (line in Coconut source)

_text: Parsec[LaTeX] = fmap(TeXRaw, _chars(many1(noneOf(_NOT_TEXT))))  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)

#: a ] that isn't the end of an argument, and the text after it
_closing: Parsec[LaTeX] = seqM(  #119 (line in Coconut source)
    char("]"),  #120 (line in Coconut source)
    fmap(lambda l: TeXSeq(TeXRaw("]"), l), option(TeXRaw(""), _text)))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


@do  #125 (line in Coconut source)
@_coconut_lazy_annotated  #126 (line in Coconut source)
async def _comment() -> Parsec[LaTeX]:  #126 (line in Coconut source)
    await char("%")  #127 (line in Coconut source)
    text = await _chars(many(noneOf("\n")))  #128 (line in Coconut source)
    await option("", string("\n"))  #129 (line in Coconut source)
    return pure(TeXComment(text))  #130 (line in Coconut source)



@do  #133 (line in Coconut source)
@_coconut_lazy_annotated  #134 (line in Coconut source)
async def _dollars() -> Parsec[LaTeX]:  #134 (line in Coconut source)
    await char("$")  #135 (line in Coconut source)
    _coconut_case_match_to_0 = await optionMaybe(char("$"))  #136 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #137 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #137 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #137 (line in Coconut source)
            _coconut_case_match_check_0 = True  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
        return fmap(_coconut_partial(TeXMath, DoubleDollar()), _blocks_till(try_(string("$$"))))  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #139 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #139 (line in Coconut source)
                _coconut_case_match_check_0 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
            return fmap(_coconut_partial(TeXMath, Dollar()), _blocks_till(char("$")))  #140 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #136 (line in Coconut source)
                _coconut.match_already_handled()  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #136 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #136 (line in Coconut source)


@do  #143 (line in Coconut source)
@_coconut_lazy_annotated  #144 (line in Coconut source)
async def _braces() -> Parsec[LaTeX]:  #144 (line in Coconut source)
    await char("{")  #145 (line in Coconut source)
    body = await _joining(many(latexBlockParser))  #146 (line in Coconut source)
    await char("}")  #147 (line in Coconut source)
    return pure(TeXBraces(body))  #148 (line in Coconut source)



@_coconut_tco  #151 (line in Coconut source)
def _end_of(name: str) -> Parsec[T.Any]:  #151 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #151 (line in Coconut source)
        (seqM)((seqM)  #152 (line in Coconut source)
        (  #151 (line in Coconut source)
        string("\\end"), spaces), string("{" + name + "}")))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_of)  #151 (line in Coconut source)


@do  #156 (line in Coconut source)
@_coconut_lazy_annotated  #157 (line in Coconut source)
async def _named_environment() -> Parsec[LaTeX]:  #157 (line in Coconut source)
    await string("\\begin{")  #158 (line in Coconut source)
    name = await _chars(many(noneOf("}")))  #159 (line in Coconut source)
    await char("}")  #160 (line in Coconut source)
    blanks = await _chars(many(char(" ")))  #161 (line in Coconut source)
    args = await _arguments  #162 (line in Coconut source)
    conf = await getState  #163 (line in Coconut source)
    if name in conf.verbatimEnvironments:  #164 (line in Coconut source)
        text = await _chars(manyTill(anyChar, _end_of(name)))  #165 (line in Coconut source)
        return pure(TeXEnv(name, fromMaybe((), args), TeXRaw(text)))  #166 (line in Coconut source)
    body = await _blocks_till(_end_of(name))  #167 (line in Coconut source)
    return pure(TeXEnv(name, fromMaybe((), args), _body_after(args, blanks, body)))  #168 (line in Coconut source)



if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _body_after(args: Maybe[_coconut.typing.Sequence[TeXArg]], blanks: str, body: LaTeX) -> LaTeX:  #171 (line in Coconut source)
        """What's in an environment, along with the spaces at its start, unless they're before arguments."""  #171 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        if _coconut.isinstance(args, Just) and _coconut.bool():  #174 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(args))[0]  #174 (line in Coconut source)
            return joined([_raw(blanks), TeXBraces(TeXEmpty()), body])  #174 (line in Coconut source)
        if _coconut.isinstance(args, Just):  #175 (line in Coconut source)
            return body  #175 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #176 (line in Coconut source)
        if _coconut.is_instance(args, _coconut_case_instance_0):  #176 (line in Coconut source)
            return joined([_raw(blanks), body])  #176 (line in Coconut source)


        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('1 args, blanks, body', {"args": 'Maybe[_coconut.typing.Sequence[TeXArg]]', "blanks": 'str', "body": 'LaTeX', "return": 'LaTeX'})  #171 (line in Coconut source)
    def _body_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """What's in an environment, along with the spaces at its start, unless they're before arguments."""  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_sentinel  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("blanks" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("blanks")  #174 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #174 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    _coconut_match_set_name_blanks = _coconut_match_temp_4  #174 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_5  #174 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] == ()):  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #174 (line in Coconut source)
                        _coconut_match_check_0 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                blanks = _coconut_match_set_name_blanks  #174 (line in Coconut source)
                body = _coconut_match_set_name_body  #174 (line in Coconut source)

                return _coconut_tail_call_of(joined)([_raw(blanks), TeXBraces(TeXEmpty()), body])  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #175 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_2 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #175 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_7  #175 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #175 (line in Coconut source)
                        _coconut_match_check_0 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                body = _coconut_match_set_name_body  #175 (line in Coconut source)

                return body  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("blanks" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("blanks")  #176 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #176 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    _coconut_match_set_name_blanks = _coconut_match_temp_10  #176 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_11  #176 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #176 (line in Coconut source)
                        _coconut_match_check_0 = None  #176 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                blanks = _coconut_match_set_name_blanks  #176 (line in Coconut source)
                body = _coconut_match_set_name_body  #176 (line in Coconut source)

                return _coconut_tail_call_of(joined)([_raw(blanks), body])  #176 (line in Coconut source)



        if not _coconut_match_check_0:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _body_after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #171 (line in Coconut source)




@_coconut_tco  #179 (line in Coconut source)
def _raw(text: str) -> LaTeX:  #179 (line in Coconut source)
    if text:  #179 (line in Coconut source)
        return _coconut_tail_call_of(TeXRaw)(text)  #179 (line in Coconut source)
    return _coconut_tail_call_of(TeXEmpty)()  #179 (line in Coconut source)


# Commands:


#: characters that are a command's name all by themselves
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #179 (line in Coconut source)


_SPECIAL = "'(),.-\"!^$&#{}%~|/:;=[]\\` "  #186 (line in Coconut source)

_is_letter: _coconut.typing.Callable[[str], bool] = lambda c: "a" <= c <= "z" or "A" <= c <= "Z"  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)


_argument: Parsec[TeXArg] = (  #191 (line in Coconut source)
    (alt)(lazy(lambda: seqM(char(  #193 (line in Coconut source)
    "["), fmap(OptArg, _blocks_till(char("]"))))),  #192 (line in Coconut source)
    lazy(lambda: seqM(char("{"), fmap(FixArg, _blocks_till(char("}")))))))  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)

#: a command's arguments, which can be {}, for none; or Nothing, if there aren't even any braces
_arguments: Parsec[Maybe[_coconut.typing.Sequence[TeXArg]]] = choice([  #197 (line in Coconut source)
    fmap(const(Just(())), try_(string("{}"))),  #198 (line in Coconut source)
    fmap(_coconut_base_compose(tuple, (Just, 0, False)), try_(many1(_argument))),  #199 (line in Coconut source)
    pure(nothing)])  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


@do  #204 (line in Coconut source)
@_coconut_lazy_annotated  #205 (line in Coconut source)
async def _command() -> Parsec[LaTeX]:  #205 (line in Coconut source)
    await char("\\")  #206 (line in Coconut source)
    _coconut_case_match_to_1 = await optionMaybe(oneOf(_SPECIAL))  #207 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #208 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #208 (line in Coconut source)
        c = _coconut.unmatched  #208 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #208 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #208 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_13[0]  #208 (line in Coconut source)
            _coconut_case_match_check_1 = True  #208 (line in Coconut source)
    if _coconut_case_match_check_1:  #208 (line in Coconut source)
        c = _coconut_match_set_name_c  #208 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #208 (line in Coconut source)
        return _special(c)  #209 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #210 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #210 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #210 (line in Coconut source)
                _coconut_case_match_check_1 = True  #210 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #210 (line in Coconut source)
            pass  #211 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #207 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #207 (line in Coconut source)
                _coconut.match_already_handled()  #207 (line in Coconut source)
            else:  #207 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #207 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #207 (line in Coconut source)

    name = await _chars(many(satisfy(_is_letter)))  #212 (line in Coconut source)
    _coconut_case_match_to_2 = await _arguments  #213 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #214 (line in Coconut source)
    if TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #214 (line in Coconut source)
        _coconut_match_set_name_args = _coconut.unmatched  #214 (line in Coconut source)
        args = _coconut.unmatched  #214 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #214 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #214 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_match_temp_15[0]  #214 (line in Coconut source)
            _coconut_case_match_check_2 = True  #214 (line in Coconut source)
    if _coconut_case_match_check_2:  #214 (line in Coconut source)
        args = _coconut_match_set_name_args  #214 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #214 (line in Coconut source)
        return pure(TeXComm(name, args))  #215 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #216 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #216 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #216 (line in Coconut source)
                _coconut_case_match_check_2 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #216 (line in Coconut source)
            return pure(TeXCommS(name))  #217 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #213 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #213 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #213 (line in Coconut source)
                _coconut.match_already_handled()  #213 (line in Coconut source)
            else:  #213 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #213 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #213 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _special(c: str) -> Parsec[LaTeX]:  #220 (line in Coconut source)
        """What's after a backslash and a character that isn't a letter."""  #220 (line in Coconut source)

        if c == "(":  #223 (line in Coconut source)
            return fmap(_coconut_partial(TeXMath, Parentheses()), _blocks_till(try_(string("\\)"))))  #223 (line in Coconut source)
        if c == "[":  #224 (line in Coconut source)
            return fmap(_coconut_partial(TeXMath, Square()), _blocks_till(try_(string("\\]"))))  #224 (line in Coconut source)
        if c == "\\":  #225 (line in Coconut source)
            return _line_break()  #225 (line in Coconut source)
        return pure(TeXCommS(c))  #226 (line in Coconut source)


else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": 'str', "return": 'Parsec[LaTeX]'})  #220 (line in Coconut source)
    def _special(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
        """What's after a backslash and a character that isn't a letter."""  #220 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not _coconut_match_check_1:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                if _coconut_match_args[0] == "(":  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(TeXMath, Parentheses()), _blocks_till(try_(string("\\)"))))  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                if _coconut_match_args[0] == "[":  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(TeXMath, Square()), _blocks_till(try_(string("\\]"))))  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                if _coconut_match_args[0] == "\\":  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                        _coconut_match_check_1 = True  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)

                return _coconut_tail_call_of(_line_break)()  #225 (line in Coconut source)

        if not _coconut_match_check_1:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #226 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_17  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_1 = True  #226 (line in Coconut source)
            if _coconut_match_check_1:  #226 (line in Coconut source)
                c = _coconut_match_set_name_c  #226 (line in Coconut source)

                return _coconut_tail_call_of(pure)(TeXCommS(c))  #226 (line in Coconut source)



        if _coconut_match_check_1 is False:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _special', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




@do  #229 (line in Coconut source)
@_coconut_lazy_annotated  #230 (line in Coconut source)
async def _line_break() -> Parsec[LaTeX]:  #230 (line in Coconut source)
    starred = await option(False, fmap(const(True), char("*")))  #231 (line in Coconut source)
    _coconut_case_match_to_3 = await optionMaybe(char("["))  #232 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #233 (line in Coconut source)
    if TYPE_CHECKING:  #233 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #233 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #233 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #233 (line in Coconut source)
            _coconut_case_match_check_3 = True  #233 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #233 (line in Coconut source)
        return pure(TeXLineBreak(nothing, starred))  #234 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #235 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #235 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #235 (line in Coconut source)
                _coconut_case_match_check_3 = True  #235 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #235 (line in Coconut source)
            pass  #236 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #232 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #232 (line in Coconut source)
                _coconut.match_already_handled()  #232 (line in Coconut source)
            else:  #232 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #232 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #232 (line in Coconut source)

    space = await label(_measure, "measure")  #237 (line in Coconut source)
    await char("]")  #238 (line in Coconut source)
    starred_after = await option(False, fmap(const(True), char("*")))  #239 (line in Coconut source)
    return pure(TeXLineBreak(Just(space), starred or starred_after))  #240 (line in Coconut source)



_UNITS = {"pt": Pt, "mm": Mm, "cm": Cm, "in": In, "ex": Ex, "em": Em}  #243 (line in Coconut source)


@do  #246 (line in Coconut source)
@_coconut_lazy_annotated  #247 (line in Coconut source)
async def _with_unit() -> Parsec[Measure]:  #247 (line in Coconut source)
    size = await _floating()  #248 (line in Coconut source)
    unit = (await _chars(count(2, anyChar))).lower()  #249 (line in Coconut source)
    return pure(_UNITS[unit](size)) if unit in _UNITS else parserFail("NaN")  #250 (line in Coconut source)



_measure: Parsec[Measure] = (alt)(try_(lazy(_with_unit)), lazy(  #253 (line in Coconut source)
    lambda: fmap(CustomMeasure, _blocks_till(lookAhead(char("]"))))))  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)


@do  #258 (line in Coconut source)
@_coconut_lazy_annotated  #259 (line in Coconut source)
async def _floating() -> Parsec[float]:  #259 (line in Coconut source)
    """A number with a fraction or an exponent."""  #260 (line in Coconut source)
    whole = await _chars(many1(digit))  #261 (line in Coconut source)
    fraction = await option("", _fraction)  #262 (line in Coconut source)
    exponent = await (option("", _exponent()) if fraction else _exponent())  #263 (line in Coconut source)
    return pure(float(whole + fraction + exponent))  #264 (line in Coconut source)



_fraction: Parsec[str] = seqM(  #267 (line in Coconut source)
    char("."), fmap((_coconut_left_section(_coconut.operator.add, ".")), _chars(label(many1(digit), "fraction"))))  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)


@do  #272 (line in Coconut source)
@_coconut_lazy_annotated  #273 (line in Coconut source)
async def _exponent() -> Parsec[str]:  #273 (line in Coconut source)
    await oneOf("eE")  #274 (line in Coconut source)
    sign = await option("", fmap(str, oneOf("+-")))  #275 (line in Coconut source)
    return fmap((_coconut_left_section(_coconut.operator.add, "e" + sign)), _chars(label(many1(digit), "exponent")))  #276 (line in Coconut source)


#: latexBlockParser :: Parser LaTeX -- one piece of LaTeX

latexBlockParser: Parsec[LaTeX] = choice([  #280 (line in Coconut source)
    label(_text, "text"),  #281 (line in Coconut source)
    label(lazy(_dollars), "inline math ($)"),  #282 (line in Coconut source)
    label(lazy(_comment), "comment"),  #283 (line in Coconut source)
    label(_closing, "text2"),  #284 (line in Coconut source)
    label(lazy(_braces), "environment"),  #285 (line in Coconut source)
    label(try_(lazy(_named_environment)), "environment"),  #286 (line in Coconut source)
    label(lazy(_command), "command")])  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)

#: latexParser :: Parser LaTeX
latexParser: Parsec[LaTeX] = _blocks_till(eof)  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)


__all__ = [  #294 (line in Coconut source)
    "defaultParserConf",  #295 (line in Coconut source)
    "errorMessages",  #296 (line in Coconut source)
    "errorPos",  #297 (line in Coconut source)
    "latexBlockParser",  #298 (line in Coconut source)
    "latexParser",  #299 (line in Coconut source)
    "Message",  #300 (line in Coconut source)
    "messageString",  #301 (line in Coconut source)
    "ParseError",  #302 (line in Coconut source)
    "parseLaTeX",  #303 (line in Coconut source)
    "parseLaTeXFile",  #304 (line in Coconut source)
    "parseLaTeXFileWith",  #305 (line in Coconut source)
    "parseLaTeXWith",  #306 (line in Coconut source)
    "ParserConf",  #307 (line in Coconut source)
    "sourceColumn",  #308 (line in Coconut source)
    "sourceLine",  #309 (line in Coconut source)
    "sourceName",  #310 (line in Coconut source)
    "SourcePos"]  #311 (line in Coconut source)
