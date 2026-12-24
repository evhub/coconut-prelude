#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73637d3c

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/DefinitionList.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.DefinitionList: a term, and its definitions after ":"s
on the lines below it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.instances import instance  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.instances import overloaded  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockNode  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockSpec  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartMatch  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartResult  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import addNodeToStack  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import bspec  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import defaultFinalizer  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import getBlockOutput  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import getBlockText  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import nonindentedStart  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import renderChildren  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import runInlineParser  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import tightened  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _always_continue  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _closed  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _is_type  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _modify  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _new_node  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _render_all  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _with_children  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _with_data  #11 (line in Coconut source)
from prelude.Commonmark.Html import Html  #35 (line in Coconut source)
from prelude.Commonmark.Html import htmlBlock  #35 (line in Coconut source)
from prelude.Commonmark.Html import htmlRaw  #35 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #36 (line in Coconut source)
from prelude.Commonmark.Tokens import SourcePos  #37 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #37 (line in Coconut source)
from prelude.Commonmark.TokParsers import blankLine  #38 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #38 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleUpToSpaces  #38 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #38 (line in Coconut source)
from prelude.Commonmark.TokParsers import lineEnd  #38 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #38 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #38 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  #47 (line in Coconut source)
from prelude.Commonmark.Types import LooseList  #47 (line in Coconut source)
from prelude.Commonmark.Types import TightList  #47 (line in Coconut source)
from prelude.Text.Parsec import choice  #48 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #48 (line in Coconut source)
from prelude.Text.Parsec import getState  #48 (line in Coconut source)
from prelude.Text.Parsec import lazy  #48 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #48 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #48 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #48 (line in Coconut source)
from prelude.Text.Parsec import try_  #48 (line in Coconut source)


@overloaded  #60 (line in Coconut source)
@_coconut_tco  #61 (line in Coconut source)
def definitionList(tp: T.Any, spacing: ListSpacing, items: T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]) -> T.Any:  #61 (line in Coconut source)
    """
    definitionList :: HasDefinitionList il bl => ListSpacing -> [(il, [bl])] -> bl
    -- first, it's given the type of the result, which implements this with a
    --  static method __definitionList__
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasDefinitionList", tp)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definitionList)  #60 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _item(spacing: ListSpacing, term: Html, definitions: T.List[Html]) -> Html:  #70 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([htmlBlock("dt", term), *(  #71 (line in Coconut source)
        htmlBlock(  #72 (line in Coconut source)
            "dd",  #73 (line in Coconut source)
            mappend(htmlRaw("\n"), definition) if spacing == LooseList() else definition)  #74 (line in Coconut source)
        for definition in definitions)])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #70 (line in Coconut source)


@instance(Html)  #80 (line in Coconut source)
class _HtmlDefinitionList():  #81 (line in Coconut source)
    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __definitionList__(spacing: ListSpacing, items: T.List[(_coconut.typing.Tuple[Html, T.List[Html]])]) -> Html:  #83 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)(  #84 (line in Coconut source)
            "dl", mconcat([htmlRaw("\n"), *(_item(spacing, *item) for item in items)]))  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

@do  #89 (line in Coconut source)
async def _render_item(item: BlockNode) -> BlockParser[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #90 (line in Coconut source)
    term = await runInlineParser(getBlockText(item))  #91 (line in Coconut source)
    definitions = await renderChildren(item)  #92 (line in Coconut source)
    return pure((term, definitions))  #93 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_item)  #89 (line in Coconut source)


@do  #96 (line in Coconut source)
async def _render_list(node: BlockNode) -> BlockParser[T.Any]:  #97 (line in Coconut source)
    output = await getBlockOutput  #98 (line in Coconut source)
    items = [await _render_item(item) for item in node.subForest]  #99 (line in Coconut source)
    return pure(definitionList(output, node.rootLabel.blockData, items))  #100 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_list)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _list_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #103 (line in Coconut source)
    _coconut_where_loose_0 = any((item.rootLabel.blockData == LooseList() for item in node.subForest))  #105 (line in Coconut source)


    return _coconut_tail_call_of(defaultFinalizer)(_with_data(node, blockData=LooseList() if _coconut_where_loose_0 else TightList()), parent)  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_end)  #103 (line in Coconut source)


definitionListBlockSpec = BlockSpec(  #108 (line in Coconut source)
    "DefinitionList",  #109 (line in Coconut source)
    parserZero,  #110 (line in Coconut source)
    _render_list,  #111 (line in Coconut source)
    blockCanContain=lambda spec: spec.blockType == "DefinitionListItem",  #112 (line in Coconut source)
    blockContinue=_always_continue,  #113 (line in Coconut source)
    blockFinalize=_list_end)  #114 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _item_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #118 (line in Coconut source)
    return _coconut_tail_call_of(defaultFinalizer)(  #119 (line in Coconut source)
        _with_children(  #120 (line in Coconut source)
            node, list(map(tightened, node.subForest))  #121 (line in Coconut source)
        ) if node.rootLabel.blockData == TightList() else node,  #122 (line in Coconut source)
        parent)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_end)  #118 (line in Coconut source)


definitionListItemBlockSpec = BlockSpec(  #127 (line in Coconut source)
    "DefinitionListItem",  #128 (line in Coconut source)
    parserZero,  #129 (line in Coconut source)
    lambda _: parserZero,  #130 (line in Coconut source)
    blockCanContain=lambda spec: spec.blockType == "DefinitionListDefinition",  #131 (line in Coconut source)
    blockContinue=_always_continue,  #132 (line in Coconut source)
    blockFinalize=_item_end)  #133 (line in Coconut source)


@lazy  #137 (line in Coconut source)
@do  #138 (line in Coconut source)
async def _definition_start() -> BlockParser[BlockStartResult]:  #139 (line in Coconut source)
    start = await getPosition  #140 (line in Coconut source)
    await gobbleUpToSpaces(3)  #141 (line in Coconut source)
    pos = await getPosition  #142 (line in Coconut source)
    await symbol(":").__alt__(symbol("~"))  #143 (line in Coconut source)
    await lookAhead(whitespace)  #144 (line in Coconut source)
    await choice([  #145 (line in Coconut source)
        try_(  #146 (line in Coconut source)
            gobbleUpToSpaces(4).__bind__(  #147 (line in Coconut source)
                lambda n: notFollowedBy(whitespace).__fmap__(const(n)))),  #148 (line in Coconut source)
        gobbleSpaces(1),  #151 (line in Coconut source)
        lookAhead(lineEnd).__fmap__(const(1))])  #152 (line in Coconut source)
    end = await getPosition  #154 (line in Coconut source)
    st = await getState  #155 (line in Coconut source)
    if not _is_type("DefinitionListItem", st.nodeStack[0]):  #156 (line in Coconut source)
        await _take_term  #157 (line in Coconut source)
    await addNodeToStack(_new_node(  #158 (line in Coconut source)
        definitionListDefinitionBlockSpec,  #159 (line in Coconut source)
        pos,  #160 (line in Coconut source)
        blockData=end.sourceColumn - start.sourceColumn))  #161 (line in Coconut source)
    return pure(BlockStartMatch())  #163 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definition_start)  #137 (line in Coconut source)


@lazy  #166 (line in Coconut source)
@do  #167 (line in Coconut source)
async def _take_term() -> BlockParser[T.Any]:  #168 (line in Coconut source)
    """Makes the paragraph before a definition its term, in a list."""  #169 (line in Coconut source)
    st = await getState  #170 (line in Coconut source)
    tip, *rest = st.nodeStack  #171 (line in Coconut source)
    right_before = bspec(tip).blockParagraph  #172 (line in Coconut source)
    before = tip if right_before else next(iter(tip.subForest), None)  #173 (line in Coconut source)
    await guard_(before is not None and bspec(before).blockParagraph)  #174 (line in Coconut source)
    label = T.cast(BlockNode, before).rootLabel  #175 (line in Coconut source)
    outer, *others = (  #176 (line in Coconut source)
        rest if right_before else [_with_children(tip, tip.subForest[1:]), *rest])  #177 (line in Coconut source)
# (a list right before this goes on, so its items have the last one first again)
    same_list = bool(outer.subForest) and _is_type("DefinitionList", outer.subForest[0])  #180 (line in Coconut source)
    await _modify(nodeStack=([  #181 (line in Coconut source)
            _closed(outer.subForest[0]),  #183 (line in Coconut source)
            _with_children(outer, outer.subForest[1:]),  #184 (line in Coconut source)
            *others]  #185 (line in Coconut source)
        if same_list  #187 (line in Coconut source)
        else [outer, *others]))  #188 (line in Coconut source)
    starts: T.List[SourcePos] = label.blockStartPos  #190 (line in Coconut source)
    if not same_list:  #191 (line in Coconut source)
        await addNodeToStack(  #192 (line in Coconut source)
            _with_data(  #193 (line in Coconut source)
                _new_node(definitionListBlockSpec, starts[0]), blockStartPos=starts))  #194 (line in Coconut source)
    return addNodeToStack(_with_data(  #197 (line in Coconut source)
        _new_node(definitionListItemBlockSpec, starts[0]),  #198 (line in Coconut source)
        blockData=TightList() if right_before else LooseList(),  #199 (line in Coconut source)
        blockLines=label.blockLines,  #200 (line in Coconut source)
        blockStartPos=starts))  #201 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_term)  #166 (line in Coconut source)


@do  #205 (line in Coconut source)
async def _definition_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #206 (line in Coconut source)
    pos = await getPosition  #207 (line in Coconut source)
    (  #208 (line in Coconut source)
        await gobbleSpaces(node.rootLabel.blockData)  #209 (line in Coconut source)
        .__fmap__(const(()))  #210 (line in Coconut source)
        .__alt__(lookAhead(blankLine)))  #211 (line in Coconut source)
    return pure((pos, node))  #213 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definition_continue)  #205 (line in Coconut source)


definitionListDefinitionBlockSpec = BlockSpec(  #216 (line in Coconut source)
    "DefinitionListDefinition",  #217 (line in Coconut source)
    try_(_definition_start),  #218 (line in Coconut source)
    _render_all,  #219 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(":"), Symbol("~")]),  #220 (line in Coconut source)
    const(True),  #221 (line in Coconut source)
    blockContinue=_definition_continue)  #222 (line in Coconut source)

#: definitionListSpec :: (Monad m, IsBlock il bl, IsInline il, HasDefinitionList il bl) => SyntaxSpec m il bl
definitionListSpec = SyntaxSpec(syntaxBlockSpecs=[definitionListDefinitionBlockSpec,])  #226 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "definitionList",  #230 (line in Coconut source)
    "definitionListBlockSpec",  #231 (line in Coconut source)
    "definitionListItemBlockSpec",  #232 (line in Coconut source)
    "definitionListDefinitionBlockSpec",  #233 (line in Coconut source)
    "definitionListSpec"]  #234 (line in Coconut source)
