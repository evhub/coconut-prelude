#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x980bd799

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
from prelude.Commonmark.TokParsers import atLineEnd  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleUpToSpaces  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import nonindentSpaces  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbols  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #49 (line in Coconut source)
from prelude.Commonmark.Types import Attribute  #61 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #61 (line in Coconut source)
from prelude.Commonmark.Types import Format  #61 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #61 (line in Coconut source)
from prelude.Commonmark.Types import code  #61 (line in Coconut source)
from prelude.Commonmark.Types import rawBlock  #61 (line in Coconut source)
from prelude.Commonmark.Types import rawInline  #61 (line in Coconut source)
from prelude.Commonmark.Types import str_  #61 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #71 (line in Coconut source)
from prelude.Text.Parsec import choice  #71 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #71 (line in Coconut source)
from prelude.Text.Parsec import getState  #71 (line in Coconut source)
from prelude.Text.Parsec import lazy  #71 (line in Coconut source)
from prelude.Text.Parsec import many  #71 (line in Coconut source)
from prelude.Text.Parsec import many1  #71 (line in Coconut source)
from prelude.Text.Parsec import optional  #71 (line in Coconut source)
from prelude.Text.Parsec import try_  #71 (line in Coconut source)


@overloaded  #84 (line in Coconut source)
@_coconut_tco  #85 (line in Coconut source)
def div_(x: T.Any) -> T.Any:  #85 (line in Coconut source)
    """
    div_ :: HasDiv bl => bl -> bl
    -- a type implements this with __div___
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasDiv", x)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div_)  #84 (line in Coconut source)


@overloaded  #93 (line in Coconut source)
@_coconut_tco  #94 (line in Coconut source)
def spanWith(x: T.Any, attributes: Attributes) -> T.Any:  #94 (line in Coconut source)
    """
    spanWith :: HasSpan a => Attributes -> a -> a
    -- but the inlines are first here, whose type implements this with __spanWith__
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasSpan", x)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanWith)  #93 (line in Coconut source)


@instance(Html)  #102 (line in Coconut source)
class _HtmlDiv():  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __div___(self: T.Any) -> Html:  #104 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("div", mappend(htmlRaw("\n"), self))  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __spanWith__(self: T.Any, attributes: Attributes) -> Html:  #106 (line in Coconut source)
        return _coconut_tail_call_of(addAttributes)(  #106 (line in Coconut source)
            attributes, htmlInline("span", self))  #107 (line in Coconut source)


    # Attributes:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #106 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def _name_with(also: T.Tuple[str, ...]) -> Parsec[str]:  #114 (line in Coconut source)
    return _coconut_tail_call_of(many1(  #115 (line in Coconut source)
        satisfyTok(lambda tok: (isinstance)(tok.tokType, WordChars) or tok.tokContents in also)  #116 (line in Coconut source)
        ).__fmap__)(unEntity)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_with)  #114 (line in Coconut source)


_identifier: Parsec[Attribute] = try_(symbol("#").__bind__(lambda _: _name_with(("-", "_", ":", ".")))).__fmap__(  #120 (line in Coconut source)
    lambda name: ("id", name))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

_class: Parsec[Attribute] = (  #124 (line in Coconut source)
    symbol(".").__bind__(lambda _: _name_with(("-", "_"))).__fmap__(lambda name: ("class", name)))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


def _is_in_value(tok: Tok) -> bool:  #129 (line in Coconut source)
    return not (isinstance)(tok.tokType, (Spaces, LineEnd)) and tok.tokContents not in (  #130 (line in Coconut source)
        "<", ">", "=", "`", "'", '"', "}")  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_value)  #129 (line in Coconut source)


@lazy  #135 (line in Coconut source)
@do  #136 (line in Coconut source)
async def _key_value() -> Parsec[Attribute]:  #137 (line in Coconut source)
    name = await htmlAttributeName  #138 (line in Coconut source)
    await symbol("=")  #139 (line in Coconut source)
    toks = await htmlDoubleQuotedAttributeValue.__alt__(many1(satisfyTok(_is_in_value)))  #140 (line in Coconut source)
    return pure(  #141 (line in Coconut source)
        (untokenize(name), unEntity(toks[1:-1] if toks[0].tokContents == '"' else toks)))  #142 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_value)  #135 (line in Coconut source)


_attribute: Parsec[Attribute] = choice([_identifier, _class, _key_value])  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


@lazy  #149 (line in Coconut source)
@do  #150 (line in Coconut source)
async def _braces() -> Parsec[Attributes]:  #151 (line in Coconut source)
    await symbol("{")  #152 (line in Coconut source)
    await optional(whitespace)  #153 (line in Coconut source)
    first = await _attribute  #154 (line in Coconut source)
    rest = await many(try_(whitespace.__bind__(lambda _: _attribute)))  #155 (line in Coconut source)
    await optional(whitespace)  #156 (line in Coconut source)
    await symbol("}")  #157 (line in Coconut source)
    return pure((first, *rest))  #158 (line in Coconut source)


#: pAttributes :: Monad m => ParsecT [Tok] u m Attributes

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_braces)  #149 (line in Coconut source)


pAttributes: Parsec[Attributes] = many1(try_(_braces)).__fmap__(  #162 (line in Coconut source)
    lambda found: tuple(flatten(found)))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)

#: attributesSpec :: (Monad m, IsInline il) => SyntaxSpec m il bl
attributesSpec = SyntaxSpec(syntaxAttributeParsers=[pAttributes,])  #167 (line in Coconut source)


# Divs, between lines of colons:


class DivData(_coconut.NamedTuple("DivData", [("divFence", 'int'), ("divIndent", 'int'), ("divAttributes", 'Attributes')])):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('divFence', 'divIndent', 'divAttributes')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        divFence: int  #173 (line in Coconut source)
        divIndent: int  #173 (line in Coconut source)
        divAttributes: Attributes  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (divFence, divIndent, divAttributes,) = _coconut.data_field_getters(3)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('divFence', 'divIndent', 'divAttributes'))  #173 (line in Coconut source)


@lazy  #176 (line in Coconut source)
@do  #177 (line in Coconut source)
async def _div_start() -> BlockParser[BlockStartResult]:  #178 (line in Coconut source)
    before = await getPosition  #179 (line in Coconut source)
    await nonindentSpaces  #180 (line in Coconut source)
    pos = await getPosition  #181 (line in Coconut source)
    colons = await symbols(":")  #182 (line in Coconut source)
    await guard_(len(colons) >= 3)  #183 (line in Coconut source)
    await skipSpaces  #184 (line in Coconut source)
    # (a word on its own is a class)
    word = many1(satisfyTok(lambda tok: not (isinstance)(tok.tokType, (Spaces, LineEnd))))  #186 (line in Coconut source)
    attributes = await pAttributes.__alt__(  #187 (line in Coconut source)
        word.__fmap__(lambda toks: (("class", untokenize(toks)),)))  #188 (line in Coconut source)
    await skipSpaces  #190 (line in Coconut source)
    await atLineEnd  #191 (line in Coconut source)
    found = DivData(len(colons), pos.sourceColumn - before.sourceColumn, attributes)  #192 (line in Coconut source)
    await addNodeToStack(_new_node(fencedDivBlockSpec, pos, blockData=found))  #193 (line in Coconut source)
    return pure(BlockStartMatch())  #194 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_div_start)  #176 (line in Coconut source)


@do  #197 (line in Coconut source)
async def _div_end(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #198 (line in Coconut source)
    await nonindentSpaces  #199 (line in Coconut source)
    pos = await getPosition  #200 (line in Coconut source)
    colons = len(await symbols(":"))  #201 (line in Coconut source)
    await guard_(colons >= node.rootLabel.blockData.divFence)  #202 (line in Coconut source)
    await skipSpaces  #203 (line in Coconut source)
    await atLineEnd  #204 (line in Coconut source)
    st = await getState  #205 (line in Coconut source)
    inside = takewhile(  #206 (line in Coconut source)
        lambda n: not (  #207 (line in Coconut source)
            _is_type("FencedDiv", n)  #208 (line in Coconut source)
            and n.rootLabel.blockStartPos == node.rootLabel.blockStartPos),  #209 (line in Coconut source)
        st.nodeStack)  #211 (line in Coconut source)
    await guard_(  #213 (line in Coconut source)
        not any(  #214 (line in Coconut source)
            (_is_type("FencedDiv", n) and n.rootLabel.blockData.divFence <= colons  #215 (line in Coconut source)
            for n in inside)))  #216 (line in Coconut source)
    await endOfBlock  #219 (line in Coconut source)
    return pure((pos, node))  #220 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_div_end)  #197 (line in Coconut source)


@do  #223 (line in Coconut source)
async def _div_line(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #224 (line in Coconut source)
    pos = await getPosition  #225 (line in Coconut source)
    await gobbleUpToSpaces(node.rootLabel.blockData.divIndent)  #226 (line in Coconut source)
    return pure((pos, node))  #227 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_div_line)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _render_div(node: BlockNode) -> BlockParser[T.Any]:  #230 (line in Coconut source)
    return _coconut_tail_call_of(_render_all(node).__fmap__)(  #231 (line in Coconut source)
        lambda x: addAttributes(node.rootLabel.blockData.divAttributes, div_(x)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_div)  #230 (line in Coconut source)


fencedDivBlockSpec = BlockSpec(  #236 (line in Coconut source)
    "FencedDiv",  #237 (line in Coconut source)
    try_(_div_start),  #238 (line in Coconut source)
    _render_div,  #239 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(":"),]),  #240 (line in Coconut source)
    const(True),  #241 (line in Coconut source)
    blockContinue=lambda node: try_(_div_end(node)).__alt__(_div_line(node)))  #242 (line in Coconut source)

#: fencedDivSpec :: (Monad m, IsInline il, IsBlock il bl, HasDiv bl) => SyntaxSpec m il bl
fencedDivSpec = SyntaxSpec(syntaxBlockSpecs=[fencedDivBlockSpec,])  #246 (line in Coconut source)

#: bracketedSpanSpec :: (Monad m, IsInline il, HasSpan il) => SyntaxSpec m il bl
#: -- "[text]{.class}"
bracketedSpanSpec = SyntaxSpec(syntaxBracketedSpecs=[BracketedSpec(  #250 (line in Coconut source)
    "Span",  #251 (line in Coconut source)
    True,  #252 (line in Coconut source)
    nothing,  #253 (line in Coconut source)
    nothing,  #254 (line in Coconut source)
    lambda _, _name: pAttributes.__fmap__(lambda attributes: _coconut_complex_partial(spanWith, {1: attributes}, 2, ()))),])  #255 (line in Coconut source)


# Text for one format, with "{=html}" after it:


@lazy  #262 (line in Coconut source)
@do  #263 (line in Coconut source)
async def _raw_attribute() -> Parsec[Format]:  #264 (line in Coconut source)
    await symbol("{")  #265 (line in Coconut source)
    await optional(whitespace)  #266 (line in Coconut source)
    await symbol("=")  #267 (line in Coconut source)
    name = await satisfyWord(const(True))  #268 (line in Coconut source)
    await optional(whitespace)  #269 (line in Coconut source)
    await symbol("}")  #270 (line in Coconut source)
    return pure(Format(name.tokContents))  #271 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_attribute)  #262 (line in Coconut source)


_raw_format: Parsec[Format] = try_(_raw_attribute)  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)


@lazy  #277 (line in Coconut source)
@do  #278 (line in Coconut source)
async def _raw_span() -> InlineParser[T.Any]:  #279 (line in Coconut source)
    tok = await symbol("`")  #280 (line in Coconut source)
    found = await pBacktickSpan(tok)  #281 (line in Coconut source)
    output = await getOutput  #282 (line in Coconut source)
    _coconut_case_match_to_0 = found  #283 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #284 (line in Coconut source)
    if TYPE_CHECKING:  #284 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #284 (line in Coconut source)
        _coconut_match_set_name_ticks = _coconut_sentinel  #284 (line in Coconut source)
        ticks = _coconut_sentinel  #284 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #284 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #284 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #284 (line in Coconut source)
            _coconut_match_set_name_ticks = _coconut_match_temp_0[0]  #284 (line in Coconut source)
            _coconut_case_match_check_0 = True  #284 (line in Coconut source)
    if _coconut_case_match_check_0:  #284 (line in Coconut source)
        ticks = _coconut_match_set_name_ticks  #284 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #284 (line in Coconut source)
        return pure(str_(output, untokenize(ticks)))  #285 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #286 (line in Coconut source)
        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #286 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_sentinel  #286 (line in Coconut source)
            toks = _coconut_sentinel  #286 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #286 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #286 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #286 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_match_temp_1[0]  #286 (line in Coconut source)
                _coconut_case_match_check_0 = True  #286 (line in Coconut source)
        if _coconut_case_match_check_0:  #286 (line in Coconut source)
            toks = _coconut_match_set_name_toks  #286 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #286 (line in Coconut source)
            raw = untokenize(toks)  #287 (line in Coconut source)
            return _raw_format.__fmap__(lambda form: rawInline(output, form, raw)).__alt__(  #288 (line in Coconut source)
                pure(code(output, normalizeCodeSpan(raw))))  #289 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #283 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #283 (line in Coconut source)
                _coconut.match_already_handled()  #283 (line in Coconut source)
            else:  #283 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #283 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #283 (line in Coconut source)
            try: assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #283 (line in Coconut source)
            finally: pass  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_span)  #277 (line in Coconut source)


class RawData(_coconut.NamedTuple("RawData", [("rawFence", 'str'), ("rawLength", 'int'), ("rawIndent", 'int'), ("rawFormat", 'Format')])):  #293 (line in Coconut source)
    __slots__ = ()  #293 (line in Coconut source)
    _coconut_is_data = True  #293 (line in Coconut source)
    __match_args__ = ('rawFence', 'rawLength', 'rawIndent', 'rawFormat')  #293 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #293 (line in Coconut source)
    def __eq__(self, other):  #293 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #293 (line in Coconut source)
    def __hash__(self):  #293 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #293 (line in Coconut source)
    if not TYPE_CHECKING:  #293 (line in Coconut source)
        rawFence: str  #293 (line in Coconut source)
        rawLength: int  #293 (line in Coconut source)
        rawIndent: int  #293 (line in Coconut source)
        rawFormat: Format  #293 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #293 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #293 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #293 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #293 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #293 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rawFence, rawLength, rawIndent, rawFormat,) = _coconut.data_field_getters(4)  #293 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #293 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rawFence', 'rawLength', 'rawIndent', 'rawFormat'))  #293 (line in Coconut source)


@lazy  #296 (line in Coconut source)
@do  #297 (line in Coconut source)
async def _raw_start() -> BlockParser[BlockStartResult]:  #298 (line in Coconut source)
    before = await getPosition  #299 (line in Coconut source)
    await nonindentSpaces  #300 (line in Coconut source)
    pos = await getPosition  #301 (line in Coconut source)
    ticks = await many1(symbol("`")).__alt__(many1(symbol("~")))  #302 (line in Coconut source)
    await guard_(len(ticks) >= 3)  #303 (line in Coconut source)
    await skipSpaces  #304 (line in Coconut source)
    form = await _raw_format  #305 (line in Coconut source)
    await skipSpaces  #306 (line in Coconut source)
    await atLineEnd  #307 (line in Coconut source)
    found = RawData(  #308 (line in Coconut source)
        ticks[0].tokContents, len(ticks), pos.sourceColumn - before.sourceColumn, form)  #309 (line in Coconut source)
    await addNodeToStack(_new_node(rawAttributeBlockSpec, pos, blockData=found))  #311 (line in Coconut source)
    return pure(BlockStartMatch())  #312 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_start)  #296 (line in Coconut source)


@do  #315 (line in Coconut source)
async def _raw_end(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #316 (line in Coconut source)
    await nonindentSpaces  #317 (line in Coconut source)
    pos = await getPosition  #318 (line in Coconut source)
    ticks = await symbols(node.rootLabel.blockData.rawFence)  #319 (line in Coconut source)
    await guard_(len(ticks) >= node.rootLabel.blockData.rawLength)  #320 (line in Coconut source)
    await skipSpaces  #321 (line in Coconut source)
    await atLineEnd  #322 (line in Coconut source)
    await endOfBlock  #323 (line in Coconut source)
    return pure((pos, node))  #324 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_end)  #315 (line in Coconut source)


@do  #327 (line in Coconut source)
async def _raw_line(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #328 (line in Coconut source)
    pos = await getPosition  #329 (line in Coconut source)
    await gobbleUpToSpaces(node.rootLabel.blockData.rawIndent)  #330 (line in Coconut source)
    return pure((pos, node))  #331 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_line)  #327 (line in Coconut source)


rawAttributeBlockSpec = BlockSpec(  #334 (line in Coconut source)
    "RawBlock",  #335 (line in Coconut source)
    try_(_raw_start),  #336 (line in Coconut source)
    lambda node: _made(lambda output: rawBlock(  #337 (line in Coconut source)
        output, node.rootLabel.blockData.rawFormat, untokenize(getBlockText(node)[1:]))),  #338 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("`"), Symbol("~")]),  #340 (line in Coconut source)
    blockContainsLines=True,  #341 (line in Coconut source)
    blockContinue=lambda node: try_(_raw_end(node)).__alt__(_raw_line(node)))  #342 (line in Coconut source)

#: rawAttributeSpec :: (Monad m, IsBlock il bl) => SyntaxSpec m il bl
rawAttributeSpec = SyntaxSpec(  #346 (line in Coconut source)
    syntaxBlockSpecs=[rawAttributeBlockSpec,],  #347 (line in Coconut source)
    syntaxInlineParsers=[startsWith([Symbol("`"),], try_(_raw_span)),])  #348 (line in Coconut source)


__all__ = [  #352 (line in Coconut source)
    "div_",  #353 (line in Coconut source)
    "spanWith",  #354 (line in Coconut source)
    "pAttributes",  #355 (line in Coconut source)
    "attributesSpec",  #356 (line in Coconut source)
    "DivData",  #357 (line in Coconut source)
    "fencedDivBlockSpec",  #358 (line in Coconut source)
    "fencedDivSpec",  #359 (line in Coconut source)
    "bracketedSpanSpec",  #360 (line in Coconut source)
    "RawData",  #361 (line in Coconut source)
    "rawAttributeBlockSpec",  #362 (line in Coconut source)
    "rawAttributeSpec"]  #363 (line in Coconut source)
