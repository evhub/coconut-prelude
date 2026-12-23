#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9216222

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/Attributes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.Attributes: identifiers, classes, and other attributes in
braces, "{#id .class key=value}", for headings, code, links, and blocks; and
divs and spans to give them to.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.instances import instance  #11 (line in Coconut source)
from prelude.base.instances import noInstance  #11 (line in Coconut source)
from prelude.base.instances import overloaded  #11 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockNode  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockSpec  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartMatch  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartResult  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import addNodeToStack  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import endOfBlock  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import getBlockText  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import nonindentedStart  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import _is_type  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import _made  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import _new_node  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import _render_all  #13 (line in Coconut source)
from prelude.Commonmark.Entity import unEntity  #28 (line in Coconut source)
from prelude.Commonmark.Html import Html  #29 (line in Coconut source)
from prelude.Commonmark.Html import htmlBlock  #29 (line in Coconut source)
from prelude.Commonmark.Html import htmlInline  #29 (line in Coconut source)
from prelude.Commonmark.Html import htmlRaw  #29 (line in Coconut source)
from prelude.Commonmark.Inlines import BracketedSpec  #30 (line in Coconut source)
from prelude.Commonmark.Inlines import InlineParser  #30 (line in Coconut source)
from prelude.Commonmark.Inlines import getOutput  #30 (line in Coconut source)
from prelude.Commonmark.Inlines import normalizeCodeSpan  #30 (line in Coconut source)
from prelude.Commonmark.Inlines import pBacktickSpan  #30 (line in Coconut source)
from prelude.Commonmark.Inlines import startsWith  #30 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #38 (line in Coconut source)
from prelude.Commonmark.Tag import htmlAttributeName  #39 (line in Coconut source)
from prelude.Commonmark.Tag import htmlDoubleQuotedAttributeValue  #39 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #40 (line in Coconut source)
from prelude.Commonmark.Tokens import SourcePos  #40 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #40 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #40 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #40 (line in Coconut source)
from prelude.Commonmark.Tokens import WordChars  #40 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #40 (line in Coconut source)
from prelude.Commonmark.TokParsers import atLineEnd  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleUpToSpaces  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import nonindentSpaces  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbols  #41 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #41 (line in Coconut source)
from prelude.Commonmark.Types import Attribute  #53 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #53 (line in Coconut source)
from prelude.Commonmark.Types import Format  #53 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #53 (line in Coconut source)
from prelude.Commonmark.Types import code  #53 (line in Coconut source)
from prelude.Commonmark.Types import rawBlock  #53 (line in Coconut source)
from prelude.Commonmark.Types import rawInline  #53 (line in Coconut source)
from prelude.Commonmark.Types import str_  #53 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #54 (line in Coconut source)
from prelude.Text.Parsec import choice  #54 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #54 (line in Coconut source)
from prelude.Text.Parsec import getState  #54 (line in Coconut source)
from prelude.Text.Parsec import lazy  #54 (line in Coconut source)
from prelude.Text.Parsec import many  #54 (line in Coconut source)
from prelude.Text.Parsec import many1  #54 (line in Coconut source)
from prelude.Text.Parsec import optional  #54 (line in Coconut source)
from prelude.Text.Parsec import try_  #54 (line in Coconut source)


@overloaded  #67 (line in Coconut source)
@_coconut_tco  #68 (line in Coconut source)
def div_(x: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    div_ :: HasDiv bl => bl -> bl
    -- a type implements this with __div___
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasDiv", x)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div_)  #67 (line in Coconut source)


@overloaded  #76 (line in Coconut source)
@_coconut_tco  #77 (line in Coconut source)
def spanWith(x: T.Any, attributes: Attributes) -> T.Any:  #77 (line in Coconut source)
    """
    spanWith :: HasSpan a => Attributes -> a -> a
    -- but the inlines are first here, whose type implements this with __spanWith__
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasSpan", x)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanWith)  #76 (line in Coconut source)


@instance(Html)  #85 (line in Coconut source)
class _HtmlDiv():  #86 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def __div___(self: T.Any) -> Html:  #87 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("div", mappend(htmlRaw("\n"), self))  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __spanWith__(self: T.Any, attributes: Attributes) -> Html:  #89 (line in Coconut source)
        return _coconut_tail_call_of(addAttributes)(attributes, htmlInline("span", self))  #89 (line in Coconut source)


# Attributes:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #89 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _name_with(also: T.Tuple[str, ...]) -> Parsec[str]:  #95 (line in Coconut source)
    return _coconut_tail_call_of(many1(satisfyTok(lambda tok: (isinstance)(tok.tokType, WordChars) or tok.tokContents in also)).__fmap__)(unEntity)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_with)  #95 (line in Coconut source)


_identifier: Parsec[Attribute] = try_(symbol("#").__bind__(lambda _: _name_with(("-", "_", ":", ".")))).__fmap__(  #99 (line in Coconut source)
    lambda name: ("id", name))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

_class: Parsec[Attribute] = symbol(".").__bind__(lambda _: _name_with(("-", "_"))).__fmap__(lambda name: ("class", name))  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


def _is_in_value(tok: Tok) -> bool:  #106 (line in Coconut source)
    return not (isinstance)(tok.tokType, (Spaces, LineEnd)) and tok.tokContents not in ("<", ">", "=", "`", "'", '"', "}")  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_value)  #106 (line in Coconut source)


@lazy  #110 (line in Coconut source)
@do  #111 (line in Coconut source)
async def _key_value() -> Parsec[Attribute]:  #112 (line in Coconut source)
    name = await htmlAttributeName  #113 (line in Coconut source)
    await symbol("=")  #114 (line in Coconut source)
    toks = await htmlDoubleQuotedAttributeValue.__alt__(many1(satisfyTok(_is_in_value)))  #115 (line in Coconut source)
    return pure((untokenize(name), unEntity(toks[1:-1] if toks[0].tokContents == '"' else toks)))  #116 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_value)  #110 (line in Coconut source)


_attribute: Parsec[Attribute] = choice([_identifier, _class, _key_value])  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


@lazy  #122 (line in Coconut source)
@do  #123 (line in Coconut source)
async def _braces() -> Parsec[Attributes]:  #124 (line in Coconut source)
    await symbol("{")  #125 (line in Coconut source)
    await optional(whitespace)  #126 (line in Coconut source)
    first = await _attribute  #127 (line in Coconut source)
    rest = await many(try_(whitespace.__bind__(lambda _: _attribute)))  #128 (line in Coconut source)
    await optional(whitespace)  #129 (line in Coconut source)
    await symbol("}")  #130 (line in Coconut source)
    return pure((first, *rest))  #131 (line in Coconut source)


#: pAttributes :: Monad m => ParsecT [Tok] u m Attributes

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_braces)  #122 (line in Coconut source)


pAttributes: Parsec[Attributes] = many1(try_(_braces)).__fmap__(lambda found: tuple(flatten(found)))  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)

#: attributesSpec :: (Monad m, IsInline il) => SyntaxSpec m il bl
attributesSpec = SyntaxSpec(syntaxAttributeParsers=[pAttributes,])  #138 (line in Coconut source)


# Divs, between lines of colons:


class DivData(_coconut.typing.NamedTuple("DivData", [("divFence", 'int'), ("divIndent", 'int'), ("divAttributes", 'Attributes')])):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('divFence', 'divIndent', 'divAttributes')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        divFence: int  #144 (line in Coconut source)
        divIndent: int  #144 (line in Coconut source)
        divAttributes: Attributes  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (divFence, divIndent, divAttributes,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('divFence', 'divIndent', 'divAttributes'))  #144 (line in Coconut source)


@lazy  #147 (line in Coconut source)
@do  #148 (line in Coconut source)
async def _div_start() -> BlockParser[BlockStartResult]:  #149 (line in Coconut source)
    before = await getPosition  #150 (line in Coconut source)
    await nonindentSpaces  #151 (line in Coconut source)
    pos = await getPosition  #152 (line in Coconut source)
    colons = await symbols(":")  #153 (line in Coconut source)
    await guard_(len(colons) >= 3)  #154 (line in Coconut source)
    await skipSpaces  #155 (line in Coconut source)
# (a word on its own is a class)
    word = many1(satisfyTok(lambda tok: not (isinstance)(tok.tokType, (Spaces, LineEnd))))  #157 (line in Coconut source)
    attributes = await pAttributes.__alt__(word.__fmap__(lambda toks: (("class", untokenize(toks)),)))  #158 (line in Coconut source)
    await skipSpaces  #159 (line in Coconut source)
    await atLineEnd  #160 (line in Coconut source)
    found = DivData(len(colons), pos.sourceColumn - before.sourceColumn, attributes)  #161 (line in Coconut source)
    await addNodeToStack(_new_node(fencedDivBlockSpec, pos, blockData=found))  #162 (line in Coconut source)
    return pure(BlockStartMatch())  #163 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_div_start)  #147 (line in Coconut source)


@do  #166 (line in Coconut source)
async def _div_end(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #167 (line in Coconut source)
    await nonindentSpaces  #168 (line in Coconut source)
    pos = await getPosition  #169 (line in Coconut source)
    colons = len(await symbols(":"))  #170 (line in Coconut source)
    await guard_(colons >= node.rootLabel.blockData.divFence)  #171 (line in Coconut source)
    await skipSpaces  #172 (line in Coconut source)
    await atLineEnd  #173 (line in Coconut source)
    st = await getState  #174 (line in Coconut source)
    inside = takewhile(  #175 (line in Coconut source)
        lambda n: not (_is_type("FencedDiv", n) and n.rootLabel.blockStartPos == node.rootLabel.blockStartPos), st.nodeStack)  #176 (line in Coconut source)
    await guard_(not any((_is_type("FencedDiv", n) and n.rootLabel.blockData.divFence <= colons for n in inside)))  #178 (line in Coconut source)
    await endOfBlock  #179 (line in Coconut source)
    return pure((pos, node))  #180 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_div_end)  #166 (line in Coconut source)


@do  #183 (line in Coconut source)
async def _div_line(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #184 (line in Coconut source)
    pos = await getPosition  #185 (line in Coconut source)
    await gobbleUpToSpaces(node.rootLabel.blockData.divIndent)  #186 (line in Coconut source)
    return pure((pos, node))  #187 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_div_line)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _render_div(node: BlockNode) -> BlockParser[T.Any]:  #190 (line in Coconut source)
    return _coconut_tail_call_of(_render_all(node).__fmap__)(lambda x: addAttributes(node.rootLabel.blockData.divAttributes, div_(x)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_div)  #190 (line in Coconut source)


fencedDivBlockSpec = BlockSpec(  #194 (line in Coconut source)
    "FencedDiv",  #195 (line in Coconut source)
    try_(_div_start),  #196 (line in Coconut source)
    _render_div,  #197 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(":"),]),  #198 (line in Coconut source)
    const(True),  #199 (line in Coconut source)
    blockContinue=lambda node: try_(_div_end(node)).__alt__(_div_line(node)))  #200 (line in Coconut source)

#: fencedDivSpec :: (Monad m, IsInline il, IsBlock il bl, HasDiv bl) => SyntaxSpec m il bl
fencedDivSpec = SyntaxSpec(syntaxBlockSpecs=[fencedDivBlockSpec,])  #204 (line in Coconut source)

#: bracketedSpanSpec :: (Monad m, IsInline il, HasSpan il) => SyntaxSpec m il bl
#: -- "[text]{.class}"
bracketedSpanSpec = SyntaxSpec(syntaxBracketedSpecs=[BracketedSpec(  #208 (line in Coconut source)
    "Span", True, nothing, nothing, lambda _, _name: pAttributes.__fmap__(lambda attributes: _coconut_complex_partial(spanWith, {1: attributes}, 2, ()))),])  #209 (line in Coconut source)


# Text for one format, with "{=html}" after it:


@lazy  #216 (line in Coconut source)
@do  #217 (line in Coconut source)
async def _raw_attribute() -> Parsec[Format]:  #218 (line in Coconut source)
    await symbol("{")  #219 (line in Coconut source)
    await optional(whitespace)  #220 (line in Coconut source)
    await symbol("=")  #221 (line in Coconut source)
    name = await satisfyWord(const(True))  #222 (line in Coconut source)
    await optional(whitespace)  #223 (line in Coconut source)
    await symbol("}")  #224 (line in Coconut source)
    return pure(Format(name.tokContents))  #225 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_attribute)  #216 (line in Coconut source)


_raw_format: Parsec[Format] = try_(_raw_attribute)  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@lazy  #231 (line in Coconut source)
@do  #232 (line in Coconut source)
async def _raw_span() -> InlineParser[T.Any]:  #233 (line in Coconut source)
    tok = await symbol("`")  #234 (line in Coconut source)
    found = await pBacktickSpan(tok)  #235 (line in Coconut source)
    output = await getOutput  #236 (line in Coconut source)
    _coconut_case_match_to_0 = found  #237 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #238 (line in Coconut source)
    if TYPE_CHECKING:  #238 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #238 (line in Coconut source)
        _coconut_match_set_name_ticks = _coconut_sentinel  #238 (line in Coconut source)
        ticks = _coconut_sentinel  #238 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #238 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #238 (line in Coconut source)
            _coconut_match_set_name_ticks = _coconut_match_temp_0[0]  #238 (line in Coconut source)
            _coconut_case_match_check_0 = True  #238 (line in Coconut source)
    if _coconut_case_match_check_0:  #238 (line in Coconut source)
        ticks = _coconut_match_set_name_ticks  #238 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #238 (line in Coconut source)
        return pure(str_(output, untokenize(ticks)))  #239 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #240 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_sentinel  #240 (line in Coconut source)
            toks = _coconut_sentinel  #240 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #240 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #240 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_match_temp_1[0]  #240 (line in Coconut source)
                _coconut_case_match_check_0 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_0:  #240 (line in Coconut source)
            toks = _coconut_match_set_name_toks  #240 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #240 (line in Coconut source)
            raw = untokenize(toks)  #241 (line in Coconut source)
            return _raw_format.__fmap__(lambda form: rawInline(output, form, raw)).__alt__(  #242 (line in Coconut source)
                pure(code(output, normalizeCodeSpan(raw))))  #243 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #237 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #237 (line in Coconut source)
                _coconut.match_already_handled()  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #237 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #237 (line in Coconut source)
            try: assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #237 (line in Coconut source)
            finally: pass  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_span)  #231 (line in Coconut source)


class RawData(_coconut.typing.NamedTuple("RawData", [("rawFence", 'str'), ("rawLength", 'int'), ("rawIndent", 'int'), ("rawFormat", 'Format')])):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('rawFence', 'rawLength', 'rawIndent', 'rawFormat')  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        rawFence: str  #247 (line in Coconut source)
        rawLength: int  #247 (line in Coconut source)
        rawIndent: int  #247 (line in Coconut source)
        rawFormat: Format  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rawFence, rawLength, rawIndent, rawFormat,) = _coconut.data_field_getters(4)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rawFence', 'rawLength', 'rawIndent', 'rawFormat'))  #247 (line in Coconut source)


@lazy  #250 (line in Coconut source)
@do  #251 (line in Coconut source)
async def _raw_start() -> BlockParser[BlockStartResult]:  #252 (line in Coconut source)
    before = await getPosition  #253 (line in Coconut source)
    await nonindentSpaces  #254 (line in Coconut source)
    pos = await getPosition  #255 (line in Coconut source)
    ticks = await many1(symbol("`")).__alt__(many1(symbol("~")))  #256 (line in Coconut source)
    await guard_(len(ticks) >= 3)  #257 (line in Coconut source)
    await skipSpaces  #258 (line in Coconut source)
    form = await _raw_format  #259 (line in Coconut source)
    await skipSpaces  #260 (line in Coconut source)
    await atLineEnd  #261 (line in Coconut source)
    found = RawData(ticks[0].tokContents, len(ticks), pos.sourceColumn - before.sourceColumn, form)  #262 (line in Coconut source)
    await addNodeToStack(_new_node(rawAttributeBlockSpec, pos, blockData=found))  #263 (line in Coconut source)
    return pure(BlockStartMatch())  #264 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_start)  #250 (line in Coconut source)


@do  #267 (line in Coconut source)
async def _raw_end(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #268 (line in Coconut source)
    await nonindentSpaces  #269 (line in Coconut source)
    pos = await getPosition  #270 (line in Coconut source)
    ticks = await symbols(node.rootLabel.blockData.rawFence)  #271 (line in Coconut source)
    await guard_(len(ticks) >= node.rootLabel.blockData.rawLength)  #272 (line in Coconut source)
    await skipSpaces  #273 (line in Coconut source)
    await atLineEnd  #274 (line in Coconut source)
    await endOfBlock  #275 (line in Coconut source)
    return pure((pos, node))  #276 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_end)  #267 (line in Coconut source)


@do  #279 (line in Coconut source)
async def _raw_line(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #280 (line in Coconut source)
    pos = await getPosition  #281 (line in Coconut source)
    await gobbleUpToSpaces(node.rootLabel.blockData.rawIndent)  #282 (line in Coconut source)
    return pure((pos, node))  #283 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_line)  #279 (line in Coconut source)


rawAttributeBlockSpec = BlockSpec(  #286 (line in Coconut source)
    "RawBlock",  #287 (line in Coconut source)
    try_(_raw_start),  #288 (line in Coconut source)
    lambda node: _made(lambda output: rawBlock(  #289 (line in Coconut source)
        output, node.rootLabel.blockData.rawFormat, untokenize(getBlockText(node)[1:]))),  #290 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("`"), Symbol("~")]),  #292 (line in Coconut source)
    blockContainsLines=True,  #293 (line in Coconut source)
    blockContinue=lambda node: try_(_raw_end(node)).__alt__(_raw_line(node)))  #294 (line in Coconut source)

#: rawAttributeSpec :: (Monad m, IsBlock il bl) => SyntaxSpec m il bl
rawAttributeSpec = SyntaxSpec(  #298 (line in Coconut source)
    syntaxBlockSpecs=[rawAttributeBlockSpec,], syntaxInlineParsers=[startsWith([Symbol("`"),], try_(_raw_span)),])  #299 (line in Coconut source)


__all__ = [  #303 (line in Coconut source)
    "div_",  #304 (line in Coconut source)
    "spanWith",  #305 (line in Coconut source)
    "pAttributes",  #306 (line in Coconut source)
    "attributesSpec",  #307 (line in Coconut source)
    "DivData",  #308 (line in Coconut source)
    "fencedDivBlockSpec",  #309 (line in Coconut source)
    "fencedDivSpec",  #310 (line in Coconut source)
    "bracketedSpanSpec",  #311 (line in Coconut source)
    "RawData",  #312 (line in Coconut source)
    "rawAttributeBlockSpec",  #313 (line in Coconut source)
    "rawAttributeSpec"]  #314 (line in Coconut source)
