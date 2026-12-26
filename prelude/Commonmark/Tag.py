#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xacb4b38a

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
from prelude.Text.Parsec import Parsec  #18 (line in Coconut source)
from prelude.Text.Parsec import lazy  #18 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #18 (line in Coconut source)
from prelude.Text.Parsec import choice  #18 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #18 (line in Coconut source)
from prelude.Text.Parsec import many  #18 (line in Coconut source)
from prelude.Text.Parsec import optional  #18 (line in Coconut source)
from prelude.Text.Parsec import try_  #18 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    _Toks = _coconut.TypeAliasType("_Toks", 'T.List[Tok]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _Toks = _coconut_type_alias('_Toks', 'T.List[Tok]', _coconut.globals())  #30 (line in Coconut source)



class Enders(_coconut.NamedTuple("Enders", [("comment", '_coconut.typing.Optional[SourcePos]'), ("processing", '_coconut.typing.Optional[SourcePos]'), ("declaration", '_coconut.typing.Optional[SourcePos]'), ("cdata", '_coconut.typing.Optional[SourcePos]')])):  #33 (line in Coconut source)
    """
    data Enders
    -- where the last "-->", "?>", ">", and "]]>" of some tokens are, so that
    --  something which can't end isn't looked through to find that out, again
    --  and again. (Haskell's remembers how far it looked instead)
    """  #44 (line in Coconut source)


    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('comment', 'processing', 'declaration', 'cdata')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        comment: _coconut.typing.Optional[SourcePos]  #33 (line in Coconut source)
        processing: _coconut.typing.Optional[SourcePos]  #33 (line in Coconut source)
        declaration: _coconut.typing.Optional[SourcePos]  #33 (line in Coconut source)
        cdata: _coconut.typing.Optional[SourcePos]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment, processing, declaration, cdata,) = _coconut.data_field_getters(4)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment', 'processing', 'declaration', 'cdata'))  #33 (line in Coconut source)

def endersOf(toks: _coconut.typing.Sequence[Tok]) -> Enders:  #47 (line in Coconut source)
    """Where the last of each thing that ends a tag is."""  #48 (line in Coconut source)
    texts = list(map(((lambda _coconut_obj: _coconut_obj.tokContents) if TYPE_CHECKING else _coconut.operator.attrgetter("tokContents")), toks))  #49 (line in Coconut source)

    def last(*ending: str) -> _coconut.typing.Optional[SourcePos]:  #51 (line in Coconut source)
        return next((  #52 (line in Coconut source)
                toks[i].tokPos  #54 (line in Coconut source)
                for i in range(len(toks) - len(ending), -1, -1)  #55 (line in Coconut source)
                if texts[i] == ending[0] and texts[i:i + len(ending)] == list(ending)),  #56 (line in Coconut source)
            None)  #58 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(last, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "SourcePos": lambda: SourcePos})  #51 (line in Coconut source)


    return Enders(last("-", "-", ">"), last("?", ">"), last(">"), last("]", "]", ">"))  #61 (line in Coconut source)


#: defaultEnders :: Enders
#: -- for no tokens
if not TYPE_CHECKING: _coconut_lazy_annotate_def(endersOf)  #47 (line in Coconut source)


defaultEnders = Enders(None, None, None, None)  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _ends(found: _coconut.typing.Optional[SourcePos]) -> Parsec[T.Any]:  #69 (line in Coconut source)
    """Whether what ends a tag is still to come."""  #70 (line in Coconut source)
    return _coconut_tail_call_of(getPosition.__bind__)(lambda pos: guard_(found is not None and not posLT(found, pos)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #69 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _raw(p: Parsec[T.Any]) -> Parsec[_Toks]:  #74 (line in Coconut source)
    return _coconut_tail_call_of(try_)(withRaw(p).__fmap__(_coconut.operator.itemgetter((1))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _is_name(word: str) -> bool:  #77 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        return word.isascii() and word[:1].isalpha()  #77 (line in Coconut source)
    else:  #77 (line in Coconut source)
        _coconut_tail_operand_0 = word.isascii()  #77 (line in Coconut source)
        if not _coconut_tail_operand_0:  #77 (line in Coconut source)
            return _coconut_tail_operand_0  #77 (line in Coconut source)
        return _coconut_tail_call_of(word[:1].isalpha)()  #77 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_name)  #77 (line in Coconut source)


@lazy  #80 (line in Coconut source)
@do  #81 (line in Coconut source)
async def _tag_name() -> Parsec[T.Any]:  #82 (line in Coconut source)
    await satisfyWord(_is_name)  #83 (line in Coconut source)
    return many(symbol("-").__alt__(satisfyWord(str.isascii)))  #84 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_name)  #80 (line in Coconut source)


@lazy  #87 (line in Coconut source)
@do  #88 (line in Coconut source)
async def _attribute_name() -> Parsec[T.Any]:  #89 (line in Coconut source)
    await choice([satisfyWord(_is_name), symbol("_"), symbol(":")])  #90 (line in Coconut source)
    return many(  #91 (line in Coconut source)
        choice([  #92 (line in Coconut source)
                satisfyWord(str.isascii),  #94 (line in Coconut source)
                symbol("_"),  #95 (line in Coconut source)
                symbol("-"),  #96 (line in Coconut source)
                symbol("."),  #97 (line in Coconut source)
                symbol(":")]))  #98 (line in Coconut source)


#: htmlAttributeName :: ParsecT [Tok] s m [Tok]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_name)  #87 (line in Coconut source)


htmlAttributeName: Parsec[_Toks] = _raw(_attribute_name)  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _quoted(quote: str) -> Parsec[_Toks]:  #108 (line in Coconut source)
    @do  #109 (line in Coconut source)
    async def value() -> Parsec[T.Any]:  #110 (line in Coconut source)
        await symbol(quote)  #111 (line in Coconut source)
        await takeWhileTok(lambda tok: tok.tokContents != quote)  #112 (line in Coconut source)
        return symbol(quote)  #113 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"Parsec": lambda: Parsec, "T": lambda: T})  #109 (line in Coconut source)


    return _coconut_tail_call_of(_raw)(value())  #115 (line in Coconut source)


#: htmlDoubleQuotedAttributeValue :: ParsecT [Tok] s m [Tok]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #108 (line in Coconut source)


htmlDoubleQuotedAttributeValue: Parsec[_Toks] = _quoted('"')  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


def _unquoted(tok: Tok) -> bool:  #122 (line in Coconut source)
    return not (isinstance)(tok.tokType, (Spaces, LineEnd)) and tok.tokContents not in (  #123 (line in Coconut source)
        "<", ">", "=", "`", "'", '"')  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unquoted)  #122 (line in Coconut source)


@lazy  #128 (line in Coconut source)
@do  #129 (line in Coconut source)
async def _some_unquoted() -> Parsec[_Toks]:  #130 (line in Coconut source)
    toks = await takeWhileTok(_unquoted)  #131 (line in Coconut source)
    await guard_(toks)  #132 (line in Coconut source)
    return pure(toks)  #133 (line in Coconut source)


#: htmlAttributeValue :: ParsecT [Tok] s m [Tok]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_unquoted)  #128 (line in Coconut source)


htmlAttributeValue: Parsec[_Toks] = choice(  #137 (line in Coconut source)
    [_some_unquoted, _quoted("'"), htmlDoubleQuotedAttributeValue])  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)


@lazy  #142 (line in Coconut source)
@do  #143 (line in Coconut source)
async def _value_after_equals() -> Parsec[T.Any]:  #144 (line in Coconut source)
    await optional(whitespace)  #145 (line in Coconut source)
    await symbol("=")  #146 (line in Coconut source)
    await optional(whitespace)  #147 (line in Coconut source)
    return htmlAttributeValue  #148 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_after_equals)  #142 (line in Coconut source)


@lazy  #151 (line in Coconut source)
@do  #152 (line in Coconut source)
async def _attribute() -> Parsec[T.Any]:  #153 (line in Coconut source)
    await whitespace  #154 (line in Coconut source)
    await htmlAttributeName  #155 (line in Coconut source)
    return optional(try_(_value_after_equals))  #156 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute)  #151 (line in Coconut source)


@lazy  #159 (line in Coconut source)
@do  #160 (line in Coconut source)
async def _open_tag() -> Parsec[T.Any]:  #161 (line in Coconut source)
    await _tag_name  #162 (line in Coconut source)
    await many(try_(_attribute))  #163 (line in Coconut source)
    await optional(whitespace)  #164 (line in Coconut source)
    await optional(symbol("/"))  #165 (line in Coconut source)
    return symbol(">")  #166 (line in Coconut source)


#: htmlOpenTag :: ParsecT [Tok] s m [Tok]
#: -- without its "<"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_tag)  #159 (line in Coconut source)


htmlOpenTag: Parsec[_Toks] = _raw(_open_tag)  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)


@lazy  #174 (line in Coconut source)
@do  #175 (line in Coconut source)
async def _closing_tag() -> Parsec[T.Any]:  #176 (line in Coconut source)
    await symbol("/")  #177 (line in Coconut source)
    await _tag_name  #178 (line in Coconut source)
    await optional(whitespace)  #179 (line in Coconut source)
    return symbol(">")  #180 (line in Coconut source)


#: htmlClosingTag :: ParsecT [Tok] s m [Tok]
#: -- without its "<"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closing_tag)  #174 (line in Coconut source)


htmlClosingTag: Parsec[_Toks] = _raw(_closing_tag)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)


def _word(text: str) -> Parsec[T.Any]:  #188 (line in Coconut source)
    """Exactly these symbols."""  #189 (line in Coconut source)
    return reduce(lambda p, q: p.__bind__(lambda _: q), map(symbol, text))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #188 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _until(ending: str) -> Parsec[T.Any]:  #193 (line in Coconut source)
    """Everything up to the first of these symbols, and that."""  #194 (line in Coconut source)
    return _coconut_tail_call_of(try_(_word(ending)).__alt__)(  #195 (line in Coconut source)
        takeWhileTok(lambda tok: tok.tokContents != ending[0]).__bind__(lambda toks: (  #196 (line in Coconut source)
            _until(ending) if toks else symbol(ending[0]).__bind__(lambda _: _until(ending)))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #193 (line in Coconut source)


@do  #202 (line in Coconut source)
async def _comment(enders: Enders) -> Parsec[T.Any]:  #203 (line in Coconut source)
    await _word("!--")  #204 (line in Coconut source)
    return choice([  #205 (line in Coconut source)
        symbol(">"),  #206 (line in Coconut source)
        try_(_word("->")),  #207 (line in Coconut source)
        _ends(enders.comment).__bind__(lambda _: _until("-->"))])  #208 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment)  #202 (line in Coconut source)


@do  #212 (line in Coconut source)
async def _processing(enders: Enders) -> Parsec[T.Any]:  #213 (line in Coconut source)
    await symbol("?")  #214 (line in Coconut source)
    await _ends(enders.processing)  #215 (line in Coconut source)
    return _until("?>")  #216 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_processing)  #212 (line in Coconut source)


@do  #219 (line in Coconut source)
async def _declaration(enders: Enders) -> Parsec[T.Any]:  #220 (line in Coconut source)
    await symbol("!")  #221 (line in Coconut source)
    await _ends(enders.declaration)  #222 (line in Coconut source)
    await satisfyWord(lambda name: name.isascii() and name.isalpha())  #223 (line in Coconut source)
    await whitespace  #224 (line in Coconut source)
    return _until(">")  #225 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declaration)  #219 (line in Coconut source)


@do  #228 (line in Coconut source)
async def _cdata(enders: Enders) -> Parsec[T.Any]:  #229 (line in Coconut source)
    await _word("![")  #230 (line in Coconut source)
    await satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: "CDATA"}, 2, ())))  #231 (line in Coconut source)
    await symbol("[")  #232 (line in Coconut source)
    await _ends(enders.cdata)  #233 (line in Coconut source)
    return _until("]]>")  #234 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cdata)  #228 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def htmlTag(enders: Enders) -> Parsec[_Toks]:  #237 (line in Coconut source)
    """
    htmlTag :: ParsecT [Tok] s (StateT Enders m) [Tok]
    -- any tag, comment, processing instruction, declaration, or CDATA
    --  section, without its "<". It's given the endersOf the tokens
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #243 (line in Coconut source)
        htmlOpenTag,  #244 (line in Coconut source)
        htmlClosingTag,  #245 (line in Coconut source)
        *map(lambda p: _raw(p(enders)), [_comment, _processing, _declaration, _cdata])])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlTag)  #237 (line in Coconut source)


__all__ = [  #250 (line in Coconut source)
    "Enders",  #251 (line in Coconut source)
    "endersOf",  #252 (line in Coconut source)
    "defaultEnders",  #253 (line in Coconut source)
    "htmlAttributeName",  #254 (line in Coconut source)
    "htmlDoubleQuotedAttributeValue",  #255 (line in Coconut source)
    "htmlAttributeValue",  #256 (line in Coconut source)
    "htmlOpenTag",  #257 (line in Coconut source)
    "htmlClosingTag",  #258 (line in Coconut source)
    "htmlTag"]  #259 (line in Coconut source)
