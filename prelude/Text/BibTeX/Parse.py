#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5be47f72

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/BibTeX/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.BibTeX.Parse (the bibtex package): parsers (of prelude.Text.Parsec) for
files of references.

    parse(file, "", '@misc{x, title = "A {B}", year = 2010}')
    # Right(x=[Entry(entryType='misc', identifier='x', fields=[('title', 'A {B}'), ('year', '2010')])])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import alt  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.Data.List.Split import splitWhen  #13 (line in Coconut source)
from prelude.Text.BibTeX.Entry import Entry  #14 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #15 (line in Coconut source)
from prelude.Text.Parsec import alphaNum  #15 (line in Coconut source)
from prelude.Text.Parsec import between  #15 (line in Coconut source)
from prelude.Text.Parsec import char  #15 (line in Coconut source)
from prelude.Text.Parsec import choice  #15 (line in Coconut source)
from prelude.Text.Parsec import digit  #15 (line in Coconut source)
from prelude.Text.Parsec import lazy  #15 (line in Coconut source)
from prelude.Text.Parsec import letter  #15 (line in Coconut source)
from prelude.Text.Parsec import many  #15 (line in Coconut source)
from prelude.Text.Parsec import many1  #15 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #15 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #15 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy  #15 (line in Coconut source)
from prelude.Text.Parsec import skipMany  #15 (line in Coconut source)
from prelude.Text.Parsec import space  #15 (line in Coconut source)
from prelude.Text.Parsec import try_  #15 (line in Coconut source)
from prelude.Text.Parsec.Language import emptyDef  #33 (line in Coconut source)
from prelude.Text.Parsec.Token import makeTokenParser  #34 (line in Coconut source)


_lexer: T.Any = makeTokenParser(  #37 (line in Coconut source)
    emptyDef._replace(commentLine="%", identStart=alphaNum, identLetter=alphaNum))  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def _chars(p: Parsec[_coconut.typing.Sequence[str]]) -> Parsec[str]:  #42 (line in Coconut source)
    return _coconut_tail_call_of(fmap)("".join, p)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chars)  #42 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def skippingSpace(p: Parsec[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #45 (line in Coconut source)
    """
    skippingSpace :: Parser a -> Parser a
    -- p, and then any space
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: seqM(skipMany(space), pure(x)))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skippingSpace)  #45 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def skippingLeadingSpace(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #53 (line in Coconut source)
    """
    skippingLeadingSpace :: Parser a -> Parser a
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(seqM)(skipMany(space), p)  #57 (line in Coconut source)


#: identifier :: Parser String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(skippingLeadingSpace)  #53 (line in Coconut source)


identifier: Parsec[str] = _lexer.identifier  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: bibIdentifier :: Parser String -- the name of a reference or a field
bibIdentifier: Parsec[str] = _lexer.lexeme(  #64 (line in Coconut source)
    ((alt)(alphaNum, char("_"))).__bind__(  #65 (line in Coconut source)
        lambda c: fmap((_coconut_left_section(_coconut.operator.add, c)), _chars(many((alt)(alphaNum, oneOf("&;:-_.?+/")))))))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def texSequence(close: str) -> Parsec[str]:  #71 (line in Coconut source)
    """
    texSequence :: Char -> Parser String
    -- LaTeX up to a character that ends it
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_chars)(many(texBlock(close)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(texSequence)  #71 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def texBlock(close: str) -> Parsec[str]:  #79 (line in Coconut source)
    """
    texBlock :: Char -> Parser String
    -- something in braces, a command of one character, or any other character
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(choice)(  #84 (line in Coconut source)
        [(fmap)(lambda s: "{" + s + "}",  #87 (line in Coconut source)
        between(  #85 (line in Coconut source)
            char("{"), char("}"), lazy(lambda: texSequence("}")))),  #86 (line in Coconut source)
        (fmap)(  #88 (line in Coconut source)
            lambda c: "\\" + c,  #89 (line in Coconut source)
        seqM(char("\\"), (alt)(oneOf("_{}[]$|'`^&%\".,~# "), letter))),  #88 (line in Coconut source)
        noneOf(close)])  #91 (line in Coconut source)


#: value :: Parser String -- a word, a number, or something in braces or quotes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(texBlock)  #79 (line in Coconut source)


value: Parsec[str] = choice([  #96 (line in Coconut source)
    _lexer.lexeme(_chars(many1(letter))),  #97 (line in Coconut source)
    _lexer.lexeme(_chars(many1(digit))),  #98 (line in Coconut source)
    _lexer.braces(texSequence("}")),  #99 (line in Coconut source)
    _lexer.lexeme(between(char('"'), char('"'), texSequence('"')))])  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: assignment :: Parser (String, String)
assignment: Parsec[(_coconut.typing.Tuple[str, str])] = bibIdentifier.__bind__(  #104 (line in Coconut source)
    lambda name: seqM(_lexer.symbol("="), fmap(_coconut_partial((_coconut_comma_op), name), value)))  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


@do  #109 (line in Coconut source)
@_coconut_lazy_annotated  #110 (line in Coconut source)
async def _entry() -> Parsec[Entry]:  #110 (line in Coconut source)
    entry_type = await seqM(char("@"), identifier)  #111 (line in Coconut source)
    return _lexer.braces(_record(entry_type))  #112 (line in Coconut source)



@do  #115 (line in Coconut source)
@_coconut_lazy_annotated  #116 (line in Coconut source)
async def _record(entry_type: str) -> Parsec[Entry]:  #116 (line in Coconut source)
    name = await try_(bibIdentifier)  #117 (line in Coconut source)
    await _lexer.comma  #118 (line in Coconut source)
    fields = await sepEndBy(assignment, _lexer.comma)  #119 (line in Coconut source)
    return pure(Entry(entry_type, name, fields))  #120 (line in Coconut source)


#: entry :: Parser Entry.T

entry: Parsec[Entry] = _entry()  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)

#: comment :: Parser String -- anything that's between references
comment: Parsec[str] = _chars(many(noneOf("@")))  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)

#: file :: Parser [Entry.T]
file: Parsec[_coconut.typing.Sequence[Entry]] = seqM(comment, sepEndBy(entry, comment))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


# What fields hold:


def splitSepList(sep: str, s: str) -> _coconut.typing.Sequence[str]:  #136 (line in Coconut source)
    """
    splitSepList :: Char -> String -> [String]
    """  #139 (line in Coconut source)
    return [part.lstrip(" ") for part in s.split(sep)]  #140 (line in Coconut source)


#: splitCommaSepList :: String -> [String]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitSepList)  #136 (line in Coconut source)


splitCommaSepList = _coconut_partial(splitSepList, ",")  #144 (line in Coconut source)


def splitAuthorList(s: str) -> _coconut.typing.Sequence[str]:  #147 (line in Coconut source)
    """
    splitAuthorList :: String -> [String]
    -- the names that have "and" between them
    """  #151 (line in Coconut source)
    return [" ".join(name) for name in splitWhen((_coconut_complex_partial(_coconut.operator.eq, {1: "and"}, 2, ())), s.split())]  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAuthorList)  #147 (line in Coconut source)


__all__ = [  #155 (line in Coconut source)
    "assignment",  #156 (line in Coconut source)
    "bibIdentifier",  #157 (line in Coconut source)
    "comment",  #158 (line in Coconut source)
    "entry",  #159 (line in Coconut source)
    "file",  #160 (line in Coconut source)
    "identifier",  #161 (line in Coconut source)
    "skippingLeadingSpace",  #162 (line in Coconut source)
    "skippingSpace",  #163 (line in Coconut source)
    "splitAuthorList",  #164 (line in Coconut source)
    "splitCommaSepList",  #165 (line in Coconut source)
    "splitSepList",  #166 (line in Coconut source)
    "texBlock",  #167 (line in Coconut source)
    "texSequence",  #168 (line in Coconut source)
    "value"]  #169 (line in Coconut source)
