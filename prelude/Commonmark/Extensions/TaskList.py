#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94883112

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
def taskList(  #55 (line in Coconut source)
    tp: T.Any,  #56 (line in Coconut source)
    listType: ListType,  #57 (line in Coconut source)
    spacing: ListSpacing,  #58 (line in Coconut source)
    items: T.List[(_coconut.typing.Tuple[bool, T.Any])]  #59 (line in Coconut source)
    ) -> T.Any:  #60 (line in Coconut source)
    """
    taskList :: HasTaskList il bl => ListType -> ListSpacing -> [(Bool, bl)] -> bl
    -- first, it's given the type of the result, which implements this with a
    --  static method __taskList__
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasTaskList", tp)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taskList)  #54 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _with_checkbox(checked: bool, item: Html) -> Html:  #69 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(addAttributes([  #70 (line in Coconut source)
            ("type", "checkbox"),  #72 (line in Coconut source)
            ("disabled", ""),  #73 (line in Coconut source)
            *([("checked", ""),] if checked else [])],  #74 (line in Coconut source)
        htmlInline("input", None))  #76 (line in Coconut source)
        , item)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_checkbox)  #69 (line in Coconut source)


@instance(Html)  #80 (line in Coconut source)
class _HtmlTaskList():  #81 (line in Coconut source)
    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __taskList__(  #83 (line in Coconut source)
        listType: ListType,  #84 (line in Coconut source)
        spacing: ListSpacing,  #85 (line in Coconut source)
        items: T.List[(_coconut.typing.Tuple[bool, Html])]  #86 (line in Coconut source)
        ) -> Html:  #87 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(  #88 (line in Coconut source)
            ("class", "task-list"),  #89 (line in Coconut source)
            list_(Html, listType, spacing, list(starmap(_with_checkbox, items))))  #90 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)

class TaskItemData(_coconut.NamedTuple("TaskItemData", [("listItemType", 'ListType'), ("listItemChecked", 'bool'), ("listItemIndent", 'int'), ("listItemBlanksInside", 'bool'), ("listItemBlanksAtEnd", 'bool')])):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('listItemType', 'listItemChecked', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        listItemType: ListType  #94 (line in Coconut source)
        listItemChecked: bool  #94 (line in Coconut source)
        listItemIndent: int  #94 (line in Coconut source)
        listItemBlanksInside: bool  #94 (line in Coconut source)
        listItemBlanksAtEnd: bool  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listItemType, listItemChecked, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd,) = _coconut.data_field_getters(5)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    def __new__(cls,  #94 (line in Coconut source)
        listItemType: ListType,  #95 (line in Coconut source)
        listItemChecked: bool,  #96 (line in Coconut source)
        listItemIndent: int,  #97 (line in Coconut source)
        listItemBlanksInside: bool=False,  #98 (line in Coconut source)
        listItemBlanksAtEnd: bool=False):  #99 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (listItemType, listItemChecked, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #94 (line in Coconut source)
        _field_defaults = {"listItemBlanksInside": __new__.__defaults__[0], "listItemBlanksAtEnd": __new__.__defaults__[1]}  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listItemType', 'listItemChecked', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd'))  #94 (line in Coconut source)


@lazy  #103 (line in Coconut source)
@do  #104 (line in Coconut source)
async def _checkbox() -> BlockParser[bool]:  #105 (line in Coconut source)
    await gobbleUpToSpaces(3)  #106 (line in Coconut source)
    await symbol("[")  #107 (line in Coconut source)
    checked = await spaceTok.__fmap__(const(False)).__alt__(  #108 (line in Coconut source)
        satisfyTok(lambda tok: tok.tokContents in ("x", "X")).__fmap__(const(True)))  #109 (line in Coconut source)
    await symbol("]")  #111 (line in Coconut source)
    return pure(checked)  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checkbox)  #103 (line in Coconut source)


@lazy  #115 (line in Coconut source)
@do  #116 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #117 (line in Coconut source)
    start = await getPosition  #118 (line in Coconut source)
    await gobbleUpToSpaces(3)  #119 (line in Coconut source)
    pos = await getPosition  #120 (line in Coconut source)
    kind = await bulletListMarker  #121 (line in Coconut source)
    end = await getPosition  #122 (line in Coconut source)
    await lookAhead(whitespace)  #123 (line in Coconut source)
    spaces = await try_(  #124 (line in Coconut source)
        gobbleUpToSpaces(4).__bind__(lambda n: notFollowedBy(whitespace).__fmap__(const(n)))  #125 (line in Coconut source)
        ).__alt__(gobbleSpaces(1))  #126 (line in Coconut source)
    checked = await _checkbox  #127 (line in Coconut source)
    await lookAhead(whitespace)  #128 (line in Coconut source)
    await _add_item(  #129 (line in Coconut source)
        taskListBlockSpec,  #130 (line in Coconut source)
        taskListItemBlockSpec,  #131 (line in Coconut source)
        pos,  #132 (line in Coconut source)
        TaskItemData(kind, checked, end.sourceColumn - start.sourceColumn + spaces))  #133 (line in Coconut source)
    # (a blank line here is only the end of this one, if there's another)
    blank = await option(  #136 (line in Coconut source)
        False,  #137 (line in Coconut source)
        try_(blankLine.__bind__(lambda _: lookAhead(blankLine))).__alt__(  #138 (line in Coconut source)
            lookAhead(blankLine)  #139 (line in Coconut source)
        ).__fmap__(const(True)))  #140 (line in Coconut source)
    if not blank:  #142 (line in Coconut source)
        text_pos = await getPosition  #143 (line in Coconut source)
        toks = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #144 (line in Coconut source)
        await addNodeToStack(_new_node(paraSpec, text_pos, blockLines=[toks,]))  #145 (line in Coconut source)
    return pure(BlockStartMatch())  #146 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #115 (line in Coconut source)


@do  #149 (line in Coconut source)
async def _render(node: BlockNode) -> BlockParser[T.Any]:  #150 (line in Coconut source)
    output = await getBlockOutput  #151 (line in Coconut source)
    items = await renderChildren(node)  #152 (line in Coconut source)
    checked = [item.rootLabel.blockData.listItemChecked for item in node.subForest]  #153 (line in Coconut source)
    found = node.rootLabel.blockData  #154 (line in Coconut source)
    return pure(  #155 (line in Coconut source)
        taskList(output, found.listType, found.listSpacing, list(zip(checked, items))))  #156 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #149 (line in Coconut source)


taskListBlockSpec = BlockSpec(  #160 (line in Coconut source)
    "TaskList",  #161 (line in Coconut source)
    parserZero,  #162 (line in Coconut source)
    _render,  #163 (line in Coconut source)
    blockCanContain=lambda spec: spec.blockType == "TaskListItem",  #164 (line in Coconut source)
    blockContinue=_always_continue,  #165 (line in Coconut source)
    blockFinalize=_list_end)  #166 (line in Coconut source)

taskListItemBlockSpec = BlockSpec(  #169 (line in Coconut source)
    "TaskListItem",  #170 (line in Coconut source)
    _start,  #171 (line in Coconut source)
    _render_all,  #172 (line in Coconut source)
    lambda indent, _: indent <= 3,  #173 (line in Coconut source)
    const(True),  #174 (line in Coconut source)
    blockContinue=_item_continue,  #175 (line in Coconut source)
    blockFinalize=_item_end)  #176 (line in Coconut source)

#: taskListSpec :: (Monad m, IsBlock il bl, IsInline il, HasTaskList il bl) => SyntaxSpec m il bl
taskListSpec = SyntaxSpec(syntaxBlockSpecs=[taskListItemBlockSpec,])  #180 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "taskList",  #184 (line in Coconut source)
    "TaskItemData",  #185 (line in Coconut source)
    "taskListBlockSpec",  #186 (line in Coconut source)
    "taskListItemBlockSpec",  #187 (line in Coconut source)
    "taskListSpec"]  #188 (line in Coconut source)
