#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xad4ba693

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Commonmark/Tag.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Tag: the tags of HTML inside of a document.
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import posLT  #9 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #10 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #10 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #10 (line in Coconut source)
from prelude.Commonmark.TokParsers import takeWhileTok  #10 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #10 (line in Coconut source)
from prelude.Commonmark.TokParsers import withRaw  #10 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #11 (line in Coconut source)
from prelude.Text.Parsec import lazy  #11 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #11 (line in Coconut source)
from prelude.Text.Parsec import choice  #11 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #11 (line in Coconut source)
from prelude.Text.Parsec import many  #11 (line in Coconut source)
from prelude.Text.Parsec import optional  #11 (line in Coconut source)
from prelude.Text.Parsec import try_  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    _Toks = _coconut.TypeAliasType("_Toks", 'T.List[Tok]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _Toks = _coconut_type_alias('_Toks', 'T.List[Tok]', _coconut.globals())  #14 (line in Coconut source)



class Enders(_coconut.typing.NamedTuple("Enders", [("comment", '_coconut.typing.Optional[SourcePos]'), ("processing", '_coconut.typing.Optional[SourcePos]'), ("declaration", '_coconut.typing.Optional[SourcePos]'), ("cdata", '_coconut.typing.Optional[SourcePos]')])):  #17 (line in Coconut source)
    """
    data Enders
    -- where the last "-->", "?>", ">", and "]]>" of some tokens are, so that
    --  something which can't end isn't looked through to find that out, again
    --  and again. (Haskell's remembers how far it looked instead)
    """  #23 (line in Coconut source)


    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('comment', 'processing', 'declaration', 'cdata')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        comment: _coconut.typing.Optional[SourcePos]  #17 (line in Coconut source)
        processing: _coconut.typing.Optional[SourcePos]  #17 (line in Coconut source)
        declaration: _coconut.typing.Optional[SourcePos]  #17 (line in Coconut source)
        cdata: _coconut.typing.Optional[SourcePos]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment, processing, declaration, cdata,) = _coconut.data_field_getters(4)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment', 'processing', 'declaration', 'cdata'))  #17 (line in Coconut source)

def endersOf(toks: _coconut.typing.Sequence[Tok]) -> Enders:  #26 (line in Coconut source)
    """Where the last of each thing that ends a tag is."""  #27 (line in Coconut source)
    texts = list(map(((lambda _coconut_obj: _coconut_obj.tokContents) if TYPE_CHECKING else _coconut.operator.attrgetter("tokContents")), toks))  #28 (line in Coconut source)

    def last(*ending: str) -> _coconut.typing.Optional[SourcePos]:  #30 (line in Coconut source)
        return next((  #31 (line in Coconut source)
                toks[i].tokPos  #33 (line in Coconut source)
                for i in range(len(toks) - len(ending), -1, -1)  #34 (line in Coconut source)
                if texts[i] == ending[0] and texts[i:i + len(ending)] == list(ending)),  #35 (line in Coconut source)
            None)  #37 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(last, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "SourcePos": lambda: SourcePos})  #30 (line in Coconut source)


    return Enders(last("-", "-", ">"), last("?", ">"), last(">"), last("]", "]", ">"))  #40 (line in Coconut source)


#: defaultEnders :: Enders
#: -- for no tokens
if not TYPE_CHECKING: _coconut_lazy_annotate_def(endersOf)  #26 (line in Coconut source)


defaultEnders = Enders(None, None, None, None)  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _ends(found: _coconut.typing.Optional[SourcePos]) -> Parsec[T.Any]:  #48 (line in Coconut source)
    """Whether what ends a tag is still to come."""  #49 (line in Coconut source)
    return _coconut_tail_call_of(getPosition.__bind__)(lambda pos: guard_(found is not None and not posLT(found, pos)))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #48 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _raw(p: Parsec[T.Any]) -> Parsec[_Toks]:  #53 (line in Coconut source)
    return _coconut_tail_call_of(try_)(withRaw(p).__fmap__(_coconut.operator.itemgetter((1))))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _is_name(word: str) -> bool:  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        return word.isascii() and word[:1].isalpha()  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_tail_operand_0 = word.isascii()  #56 (line in Coconut source)
        if not _coconut_tail_operand_0:  #56 (line in Coconut source)
            return _coconut_tail_operand_0  #56 (line in Coconut source)
        return _coconut_tail_call_of(word[:1].isalpha)()  #56 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_name)  #56 (line in Coconut source)


@lazy  #59 (line in Coconut source)
@do  #60 (line in Coconut source)
async def _tag_name() -> Parsec[T.Any]:  #61 (line in Coconut source)
    await satisfyWord(_is_name)  #62 (line in Coconut source)
    return many(symbol("-").__alt__(satisfyWord(str.isascii)))  #63 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_name)  #59 (line in Coconut source)


@lazy  #66 (line in Coconut source)
@do  #67 (line in Coconut source)
async def _attribute_name() -> Parsec[T.Any]:  #68 (line in Coconut source)
    await choice([satisfyWord(_is_name), symbol("_"), symbol(":")])  #69 (line in Coconut source)
    return many(choice([satisfyWord(str.isascii), symbol("_"), symbol("-"), symbol("."), symbol(":")]))  #70 (line in Coconut source)


#: htmlAttributeName :: ParsecT [Tok] s m [Tok]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_name)  #66 (line in Coconut source)


htmlAttributeName: Parsec[_Toks] = _raw(_attribute_name)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _quoted(quote: str) -> Parsec[_Toks]:  #77 (line in Coconut source)
    @do  #78 (line in Coconut source)
    async def value() -> Parsec[T.Any]:  #79 (line in Coconut source)
        await symbol(quote)  #80 (line in Coconut source)
        await takeWhileTok(lambda tok: tok.tokContents != quote)  #81 (line in Coconut source)
        return symbol(quote)  #82 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"Parsec": lambda: Parsec, "T": lambda: T})  #78 (line in Coconut source)


    return _coconut_tail_call_of(_raw)(value())  #84 (line in Coconut source)


#: htmlDoubleQuotedAttributeValue :: ParsecT [Tok] s m [Tok]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #77 (line in Coconut source)


htmlDoubleQuotedAttributeValue: Parsec[_Toks] = _quoted('"')  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


def _unquoted(tok: Tok) -> bool:  #91 (line in Coconut source)
    return not (isinstance)(tok.tokType, (Spaces, LineEnd)) and tok.tokContents not in ("<", ">", "=", "`", "'", '"')  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unquoted)  #91 (line in Coconut source)


@lazy  #95 (line in Coconut source)
@do  #96 (line in Coconut source)
async def _some_unquoted() -> Parsec[_Toks]:  #97 (line in Coconut source)
    toks = await takeWhileTok(_unquoted)  #98 (line in Coconut source)
    await guard_(toks)  #99 (line in Coconut source)
    return pure(toks)  #100 (line in Coconut source)


#: htmlAttributeValue :: ParsecT [Tok] s m [Tok]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_unquoted)  #95 (line in Coconut source)


htmlAttributeValue: Parsec[_Toks] = choice([_some_unquoted, _quoted("'"), htmlDoubleQuotedAttributeValue])  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


@lazy  #107 (line in Coconut source)
@do  #108 (line in Coconut source)
async def _value_after_equals() -> Parsec[T.Any]:  #109 (line in Coconut source)
    await optional(whitespace)  #110 (line in Coconut source)
    await symbol("=")  #111 (line in Coconut source)
    await optional(whitespace)  #112 (line in Coconut source)
    return htmlAttributeValue  #113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_after_equals)  #107 (line in Coconut source)


@lazy  #116 (line in Coconut source)
@do  #117 (line in Coconut source)
async def _attribute() -> Parsec[T.Any]:  #118 (line in Coconut source)
    await whitespace  #119 (line in Coconut source)
    await htmlAttributeName  #120 (line in Coconut source)
    return optional(try_(_value_after_equals))  #121 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute)  #116 (line in Coconut source)


@lazy  #124 (line in Coconut source)
@do  #125 (line in Coconut source)
async def _open_tag() -> Parsec[T.Any]:  #126 (line in Coconut source)
    await _tag_name  #127 (line in Coconut source)
    await many(try_(_attribute))  #128 (line in Coconut source)
    await optional(whitespace)  #129 (line in Coconut source)
    await optional(symbol("/"))  #130 (line in Coconut source)
    return symbol(">")  #131 (line in Coconut source)


#: htmlOpenTag :: ParsecT [Tok] s m [Tok]
#: -- without its "<"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_tag)  #124 (line in Coconut source)


htmlOpenTag: Parsec[_Toks] = _raw(_open_tag)  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


@lazy  #139 (line in Coconut source)
@do  #140 (line in Coconut source)
async def _closing_tag() -> Parsec[T.Any]:  #141 (line in Coconut source)
    await symbol("/")  #142 (line in Coconut source)
    await _tag_name  #143 (line in Coconut source)
    await optional(whitespace)  #144 (line in Coconut source)
    return symbol(">")  #145 (line in Coconut source)


#: htmlClosingTag :: ParsecT [Tok] s m [Tok]
#: -- without its "<"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closing_tag)  #139 (line in Coconut source)


htmlClosingTag: Parsec[_Toks] = _raw(_closing_tag)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


def _word(text: str) -> Parsec[T.Any]:  #153 (line in Coconut source)
    """Exactly these symbols."""  #154 (line in Coconut source)
    return reduce(lambda p, q: p.__bind__(lambda _: q), map(symbol, text))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _until(ending: str) -> Parsec[T.Any]:  #158 (line in Coconut source)
    """Everything up to the first of these symbols, and that."""  #159 (line in Coconut source)
    return _coconut_tail_call_of(try_(_word(ending)).__alt__)(  #160 (line in Coconut source)
        takeWhileTok(lambda tok: tok.tokContents != ending[0]).__bind__(lambda toks: (  #161 (line in Coconut source)
            _until(ending) if toks else symbol(ending[0]).__bind__(lambda _: _until(ending)))))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #158 (line in Coconut source)


@do  #167 (line in Coconut source)
async def _comment(enders: Enders) -> Parsec[T.Any]:  #168 (line in Coconut source)
    await _word("!--")  #169 (line in Coconut source)
    return choice([  #170 (line in Coconut source)
        symbol(">"),  #171 (line in Coconut source)
        try_(_word("->")),  #172 (line in Coconut source)
        _ends(enders.comment).__bind__(lambda _: _until("-->"))])  #173 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment)  #167 (line in Coconut source)


@do  #177 (line in Coconut source)
async def _processing(enders: Enders) -> Parsec[T.Any]:  #178 (line in Coconut source)
    await symbol("?")  #179 (line in Coconut source)
    await _ends(enders.processing)  #180 (line in Coconut source)
    return _until("?>")  #181 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_processing)  #177 (line in Coconut source)


@do  #184 (line in Coconut source)
async def _declaration(enders: Enders) -> Parsec[T.Any]:  #185 (line in Coconut source)
    await symbol("!")  #186 (line in Coconut source)
    await _ends(enders.declaration)  #187 (line in Coconut source)
    await satisfyWord(lambda name: name.isascii() and name.isalpha())  #188 (line in Coconut source)
    await whitespace  #189 (line in Coconut source)
    return _until(">")  #190 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declaration)  #184 (line in Coconut source)


@do  #193 (line in Coconut source)
async def _cdata(enders: Enders) -> Parsec[T.Any]:  #194 (line in Coconut source)
    await _word("![")  #195 (line in Coconut source)
    await satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: "CDATA"}, 2, ())))  #196 (line in Coconut source)
    await symbol("[")  #197 (line in Coconut source)
    await _ends(enders.cdata)  #198 (line in Coconut source)
    return _until("]]>")  #199 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cdata)  #193 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def htmlTag(enders: Enders) -> Parsec[_Toks]:  #202 (line in Coconut source)
    """
    htmlTag :: ParsecT [Tok] s (StateT Enders m) [Tok]
    -- any tag, comment, processing instruction, declaration, or CDATA
    --  section, without its "<". It's given the endersOf the tokens
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #208 (line in Coconut source)
        htmlOpenTag,  #209 (line in Coconut source)
        htmlClosingTag,  #210 (line in Coconut source)
        *map(lambda p: _raw(p(enders)), [_comment, _processing, _declaration, _cdata])])  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlTag)  #202 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "Enders",  #216 (line in Coconut source)
    "endersOf",  #217 (line in Coconut source)
    "defaultEnders",  #218 (line in Coconut source)
    "htmlAttributeName",  #219 (line in Coconut source)
    "htmlDoubleQuotedAttributeValue",  #220 (line in Coconut source)
    "htmlAttributeValue",  #221 (line in Coconut source)
    "htmlOpenTag",  #222 (line in Coconut source)
    "htmlClosingTag",  #223 (line in Coconut source)
    "htmlTag"]  #224 (line in Coconut source)
