#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x66a0654e

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/TaskList.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.TaskList: lists whose items have a box, "- [x] done".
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.instances import instance  #9 (line in Coconut source)
from prelude.base.instances import noInstance  #9 (line in Coconut source)
from prelude.base.instances import overloaded  #9 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockNode  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockSpec  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartMatch  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartResult  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import addNodeToStack  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import bulletListMarker  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import getBlockOutput  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import paraSpec  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import renderChildren  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import _add_item  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import _always_continue  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import _item_continue  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import _item_end  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import _list_end  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import _new_node  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import _render_all  #10 (line in Coconut source)
from prelude.Commonmark.Html import Html  #29 (line in Coconut source)
from prelude.Commonmark.Html import addAttribute  #29 (line in Coconut source)
from prelude.Commonmark.Html import htmlInline  #29 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #30 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #31 (line in Coconut source)
from prelude.Commonmark.TokParsers import blankLine  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleUpToSpaces  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import spaceTok  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import takeWhileTok  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #32 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  #42 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #42 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #42 (line in Coconut source)
from prelude.Commonmark.Types import list_  #42 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #43 (line in Coconut source)
from prelude.Text.Parsec import lazy  #43 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #43 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #43 (line in Coconut source)
from prelude.Text.Parsec import option  #43 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #43 (line in Coconut source)
from prelude.Text.Parsec import try_  #43 (line in Coconut source)


@overloaded  #54 (line in Coconut source)
@_coconut_tco  #55 (line in Coconut source)
def taskList(tp: T.Any, listType: ListType, spacing: ListSpacing, items: T.List[(_coconut.typing.Tuple[bool, T.Any])]) -> T.Any:  #55 (line in Coconut source)
    """
    taskList :: HasTaskList il bl => ListType -> ListSpacing -> [(Bool, bl)] -> bl
    -- first, it's given the type of the result, which implements this with a
    --  static method __taskList__
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasTaskList", tp)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taskList)  #54 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _with_checkbox(checked: bool, item: Html) -> Html:  #64 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(addAttributes([  #65 (line in Coconut source)
            ("type", "checkbox"),  #67 (line in Coconut source)
            ("disabled", ""),  #68 (line in Coconut source)
            *([("checked", ""),] if checked else [])],  #69 (line in Coconut source)
        htmlInline("input", None))  #71 (line in Coconut source)
        , item)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_checkbox)  #64 (line in Coconut source)


@instance(Html)  #75 (line in Coconut source)
class _HtmlTaskList():  #76 (line in Coconut source)
    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __taskList__(listType: ListType, spacing: ListSpacing, items: T.List[(_coconut.typing.Tuple[bool, Html])]) -> Html:  #78 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(  #79 (line in Coconut source)
            ("class", "task-list"),  #80 (line in Coconut source)
            list_(Html, listType, spacing, list(starmap(_with_checkbox, items))))  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

class TaskItemData(_coconut.typing.NamedTuple("TaskItemData", [("listItemType", 'ListType'), ("listItemChecked", 'bool'), ("listItemIndent", 'int'), ("listItemBlanksInside", 'bool'), ("listItemBlanksAtEnd", 'bool')])):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('listItemType', 'listItemChecked', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        listItemType: ListType  #85 (line in Coconut source)
        listItemChecked: bool  #85 (line in Coconut source)
        listItemIndent: int  #85 (line in Coconut source)
        listItemBlanksInside: bool  #85 (line in Coconut source)
        listItemBlanksAtEnd: bool  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listItemType, listItemChecked, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd,) = _coconut.data_field_getters(5)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    def __new__(cls,  #85 (line in Coconut source)
        listItemType: ListType,  #86 (line in Coconut source)
        listItemChecked: bool,  #87 (line in Coconut source)
        listItemIndent: int,  #88 (line in Coconut source)
        listItemBlanksInside: bool=False,  #89 (line in Coconut source)
        listItemBlanksAtEnd: bool=False):  #90 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (listItemType, listItemChecked, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #85 (line in Coconut source)
        _field_defaults = {"listItemBlanksInside": __new__.__defaults__[0], "listItemBlanksAtEnd": __new__.__defaults__[1]}  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listItemType', 'listItemChecked', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd'))  #85 (line in Coconut source)


@lazy  #94 (line in Coconut source)
@do  #95 (line in Coconut source)
async def _checkbox() -> BlockParser[bool]:  #96 (line in Coconut source)
    await gobbleUpToSpaces(3)  #97 (line in Coconut source)
    await symbol("[")  #98 (line in Coconut source)
    checked = await spaceTok.__fmap__(const(False)).__alt__(  #99 (line in Coconut source)
        satisfyTok(lambda tok: tok.tokContents in ("x", "X")).__fmap__(const(True)))  #100 (line in Coconut source)
    await symbol("]")  #102 (line in Coconut source)
    return pure(checked)  #103 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checkbox)  #94 (line in Coconut source)


@lazy  #106 (line in Coconut source)
@do  #107 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #108 (line in Coconut source)
    start = await getPosition  #109 (line in Coconut source)
    await gobbleUpToSpaces(3)  #110 (line in Coconut source)
    pos = await getPosition  #111 (line in Coconut source)
    kind = await bulletListMarker  #112 (line in Coconut source)
    end = await getPosition  #113 (line in Coconut source)
    await lookAhead(whitespace)  #114 (line in Coconut source)
    spaces = await try_(  #115 (line in Coconut source)
        gobbleUpToSpaces(4).__bind__(lambda n: notFollowedBy(whitespace).__fmap__(const(n)))  #116 (line in Coconut source)
        ).__alt__(gobbleSpaces(1))  #117 (line in Coconut source)
    checked = await _checkbox  #118 (line in Coconut source)
    await lookAhead(whitespace)  #119 (line in Coconut source)
    await _add_item(  #120 (line in Coconut source)
        taskListBlockSpec,  #121 (line in Coconut source)
        taskListItemBlockSpec,  #122 (line in Coconut source)
        pos,  #123 (line in Coconut source)
        TaskItemData(kind, checked, end.sourceColumn - start.sourceColumn + spaces))  #124 (line in Coconut source)
# (a blank line here is only the end of this one, if there's another)
    blank = await option(  #127 (line in Coconut source)
        False,  #128 (line in Coconut source)
        try_(blankLine.__bind__(lambda _: lookAhead(blankLine))).__alt__(  #129 (line in Coconut source)
            lookAhead(blankLine)  #130 (line in Coconut source)
        ).__fmap__(const(True)))  #131 (line in Coconut source)
    if not blank:  #133 (line in Coconut source)
        text_pos = await getPosition  #134 (line in Coconut source)
        toks = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #135 (line in Coconut source)
        await addNodeToStack(_new_node(paraSpec, text_pos, blockLines=[toks,]))  #136 (line in Coconut source)
    return pure(BlockStartMatch())  #137 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #106 (line in Coconut source)


@do  #140 (line in Coconut source)
async def _render(node: BlockNode) -> BlockParser[T.Any]:  #141 (line in Coconut source)
    output = await getBlockOutput  #142 (line in Coconut source)
    items = await renderChildren(node)  #143 (line in Coconut source)
    checked = [item.rootLabel.blockData.listItemChecked for item in node.subForest]  #144 (line in Coconut source)
    found = node.rootLabel.blockData  #145 (line in Coconut source)
    return pure(  #146 (line in Coconut source)
        taskList(output, found.listType, found.listSpacing, list(zip(checked, items))))  #147 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #140 (line in Coconut source)


taskListBlockSpec = BlockSpec(  #151 (line in Coconut source)
    "TaskList",  #152 (line in Coconut source)
    parserZero,  #153 (line in Coconut source)
    _render,  #154 (line in Coconut source)
    blockCanContain=lambda spec: spec.blockType == "TaskListItem",  #155 (line in Coconut source)
    blockContinue=_always_continue,  #156 (line in Coconut source)
    blockFinalize=_list_end)  #157 (line in Coconut source)

taskListItemBlockSpec = BlockSpec(  #160 (line in Coconut source)
    "TaskListItem",  #161 (line in Coconut source)
    _start,  #162 (line in Coconut source)
    _render_all,  #163 (line in Coconut source)
    lambda indent, _: indent <= 3,  #164 (line in Coconut source)
    const(True),  #165 (line in Coconut source)
    blockContinue=_item_continue,  #166 (line in Coconut source)
    blockFinalize=_item_end)  #167 (line in Coconut source)

#: taskListSpec :: (Monad m, IsBlock il bl, IsInline il, HasTaskList il bl) => SyntaxSpec m il bl
taskListSpec = SyntaxSpec(syntaxBlockSpecs=[taskListItemBlockSpec,])  #171 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "taskList",  #175 (line in Coconut source)
    "TaskItemData",  #176 (line in Coconut source)
    "taskListBlockSpec",  #177 (line in Coconut source)
    "taskListItemBlockSpec",  #178 (line in Coconut source)
    "taskListSpec"]  #179 (line in Coconut source)
