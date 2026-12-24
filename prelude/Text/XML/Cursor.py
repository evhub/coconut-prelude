#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6402bc61

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Text/XML/Cursor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML.Cursor (from the xml-conduit package): finding things in a document, like XPath.

A Cursor is a node and where it is in the document, and an Axis is a function from a
Cursor to a list of Cursors: the ones that pass a check, or that are at some place
relative to it. Axes go together with (>=>), from first to last:

    page = fromDocument(parseText_(ParseSettings(), text))
    page |> descendant >=> element("li") >=> child >=> element("a") >=> attribute("href")
    # the addresses of all the links that are right in an item of a list

Haskell's operators do the same with fewer names, but Coconut gives all of them the same
precedence, from left to right, so what's after $// and the like needs parentheses:

    page $// (element("li") &/ element("a") >=> attribute("href"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3d_U3e  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #23 (line in Coconut source)
from prelude.Data.XML.Types import Name  #24 (line in Coconut source)
from prelude.Text.XML import Attributes  #25 (line in Coconut source)
from prelude.Text.XML import Document  #25 (line in Coconut source)
from prelude.Text.XML import Element  #25 (line in Coconut source)
from prelude.Text.XML import Node  #25 (line in Coconut source)
from prelude.Text.XML import NodeContent  #25 (line in Coconut source)
from prelude.Text.XML import NodeElement  #25 (line in Coconut source)



class Cursor():  #37 (line in Coconut source)
    """
    type Cursor = Generic.Cursor Node
    -- its node is a field; see also parent and child
    """  #41 (line in Coconut source)

    def __init__(self, node: Node, siblings: T.List[Cursor], index: int, parent: Maybe[Cursor]) -> None:  #43 (line in Coconut source)
        self.node = node  # NOQA (its fields)  #44 (line in Coconut source)
        self._siblings = siblings  # NOQA  #45 (line in Coconut source)
        self._index = index  # NOQA  #46 (line in Coconut source)
        self._parent = parent  # NOQA  #47 (line in Coconut source)
        self._children: _coconut.typing.Optional[T.List[Cursor]] = None  # NOQA (made when they're asked for)  #48 (line in Coconut source)


    def _child(self) -> T.List[Cursor]:  #50 (line in Coconut source)
        if self._children is None:  #51 (line in Coconut source)
            children: T.List[Cursor] = []  #52 (line in Coconut source)
            children.extend((Cursor(node, children, i, Just(self)) for i, node in enumerate(_nodes_in(self.node))))  # NOQA (each has to know the others)  #53 (line in Coconut source)
            self._children = children  # NOQA (made when they're asked for)  #56 (line in Coconut source)
            return children  #57 (line in Coconut source)
        return self._children  #58 (line in Coconut source)


    def __repr__(self) -> str:  #60 (line in Coconut source)
        return f"Cursor @ {self.node!r}"  #60 (line in Coconut source)


#: type Axis = Cursor -> [Cursor]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    Axis = _coconut.TypeAliasType("Axis", '_coconut.typing.Callable[[Cursor], T.List[Cursor]]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    Axis = _coconut_type_alias('Axis', '_coconut.typing.Callable[[Cursor], T.List[Cursor]]', _coconut.globals())  #64 (line in Coconut source)



def _nodes_in(node: Node) -> _coconut.typing.Sequence[Node]:  #67 (line in Coconut source)
    return node.element.elementNodes if (isinstance)(node, NodeElement) else []  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes_in)  #67 (line in Coconut source)


def fromNode(node: Node) -> Cursor:  #70 (line in Coconut source)
    """
    fromNode :: Node -> Cursor
    """  #73 (line in Coconut source)
    return Cursor(node, [], 0, nothing)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNode)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def fromDocument(document: Document) -> Cursor:  #77 (line in Coconut source)
    """
    fromDocument :: Document -> Cursor
    -- at the root element
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(fromNode)(NodeElement(document.documentRoot))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDocument)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def cut(cursor: Cursor) -> Cursor:  #85 (line in Coconut source)
    """
    cut :: Cursor -> Cursor
    -- forgets what's around it
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(fromNode)(cursor.node)  #90 (line in Coconut source)


# Places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cut)  #85 (line in Coconut source)


def parent(cursor: Cursor) -> T.List[Cursor]:  #96 (line in Coconut source)
    """
    parent :: Axis
    """  #99 (line in Coconut source)
    return [cursor._parent.x,] if (isinstance)(cursor._parent, Just) else []  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parent)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def child(cursor: Cursor) -> T.List[Cursor]:  #103 (line in Coconut source)
    """
    child :: Axis
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(cursor._child)()  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(child)  #103 (line in Coconut source)


def node(cursor: Cursor) -> Node:  #110 (line in Coconut source)
    """
    node :: Cursor -> Node
    """  #113 (line in Coconut source)
    return cursor.node  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(node)  #110 (line in Coconut source)


def precedingSibling(cursor: Cursor) -> T.List[Cursor]:  #117 (line in Coconut source)
    """
    precedingSibling :: Axis
    """  #120 (line in Coconut source)
    return cursor._siblings[:cursor._index]  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(precedingSibling)  #117 (line in Coconut source)


def followingSibling(cursor: Cursor) -> T.List[Cursor]:  #124 (line in Coconut source)
    """
    followingSibling :: Axis
    """  #127 (line in Coconut source)
    return cursor._siblings[cursor._index + 1:]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(followingSibling)  #124 (line in Coconut source)


def ancestor(cursor: Cursor) -> T.List[Cursor]:  #131 (line in Coconut source)
    """
    ancestor :: Axis
    -- the closest first
    """  #135 (line in Coconut source)
    return list(unfold(lambda at: (at._parent.x, at._parent.x) if (isinstance)(at._parent, Just) else None, cursor))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ancestor)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def descendant(cursor: Cursor) -> T.List[Cursor]:  #139 (line in Coconut source)
    """
    descendant :: Axis
    -- in the document's order
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_all_in)(child(cursor))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendant)  #139 (line in Coconut source)


def _all_in(cursors: T.List[Cursor]) -> T.List[Cursor]:  #147 (line in Coconut source)
    """Some cursors, and everything in them, in the document's order."""  #148 (line in Coconut source)
    def _coconut_where_step_0(waiting: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Cursor, T.Any])]:  #150 (line in Coconut source)
        return (waiting[0], _push(child(waiting[0]), waiting[1])) if waiting else None  #151 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Cursor": lambda: Cursor})  #150 (line in Coconut source)


    return list(unfold(_coconut_where_step_0, _push(cursors, ())))  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_in)  #147 (line in Coconut source)


def _push(cursors: T.List[Cursor], rest: T.Any) -> T.Any:  #154 (line in Coconut source)
    return reduce(lambda linked, x: (x, linked), reversed(cursors), rest)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #154 (line in Coconut source)


def preceding(cursor: Cursor) -> T.List[Cursor]:  #157 (line in Coconut source)
    """
    preceding :: Axis
    -- everything that ends before this, the last first
    """  #161 (line in Coconut source)
    return [found for at in orSelf(ancestor)(cursor) for found in reversed(_all_in(precedingSibling(at)))]  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preceding)  #157 (line in Coconut source)


def following(cursor: Cursor) -> T.List[Cursor]:  #165 (line in Coconut source)
    """
    following :: Axis
    -- everything that begins after this ends
    """  #169 (line in Coconut source)
    return [found for at in orSelf(ancestor)(cursor) for found in _all_in(followingSibling(at))]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(following)  #165 (line in Coconut source)


def orSelf(axis: Axis) -> Axis:  #173 (line in Coconut source)
    """
    orSelf :: Axis -> Axis
    -- this one, and then the axis's
    """  #177 (line in Coconut source)
    return lambda cursor: [cursor, *axis(cursor)]  #178 (line in Coconut source)


# Checks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orSelf)  #173 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    def boolean(x: T.Any) -> bool:  #184 (line in Coconut source)
        """
    bool :: Boolean a => a -> Bool
    -- a Maybe is true if it's a Just, an Either if it's a Right, and a list
    --  if it isn't empty
    """  #184 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #191 (line in Coconut source)
            return False  #191 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #192 (line in Coconut source)
            return False  #192 (line in Coconut source)
        _coconut_case_x_0 = x  #193 (line in Coconut source)
        if (isinstance)(_coconut_case_x_0, (Just, bool)):  #193 (line in Coconut source)
            return bool(_coconut_case_x_0) if (isinstance)(_coconut_case_x_0, bool) else True  #193 (line in Coconut source)
        return bool(x)  #194 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #184 (line in Coconut source)
    def boolean(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        """
    bool :: Boolean a => a -> Bool
    -- a Maybe is true if it's a Just, an Either if it's a Right, and a list
    --  if it isn't empty
    """  #184 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
        if not _coconut_match_check_0:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing):  #191 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)

                return False  #191 (line in Coconut source)

        if not _coconut_match_check_0:  #192 (line in Coconut source)
            if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left):  #192 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_0 = True  #192 (line in Coconut source)
            if _coconut_match_check_0:  #192 (line in Coconut source)

                return False  #192 (line in Coconut source)

        if not _coconut_match_check_0:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_match_check_0:  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)
                if (isinstance)(x, (Just, bool)):  #193 (line in Coconut source)

                    return bool(x) if (isinstance)(x, bool) else True  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_0 = False  #193 (line in Coconut source)

        if not _coconut_match_check_0:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #194 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_0 = True  #194 (line in Coconut source)
            if _coconut_match_check_0:  #194 (line in Coconut source)
                x = _coconut_match_set_name_x  #194 (line in Coconut source)

                return bool(x)  #194 (line in Coconut source)



        if _coconut_match_check_0 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def boolean:', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




def check(func: _coconut.typing.Callable[[Cursor], T.Any]) -> Axis:  #197 (line in Coconut source)
    """
    check :: Boolean b => (Cursor -> b) -> Axis
    """  #200 (line in Coconut source)
    return lambda cursor: [cursor,] if boolean(func(cursor)) else []  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def checkNode(func: _coconut.typing.Callable[[Node], T.Any]) -> Axis:  #204 (line in Coconut source)
    """
    checkNode :: Boolean b => (Node -> b) -> Axis
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(check)(_coconut_base_compose(node, (func, 0, False)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkNode)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def checkElement(func: _coconut.typing.Callable[[Element], T.Any]) -> Axis:  #211 (line in Coconut source)
    """
    checkElement :: Boolean b => (Element -> b) -> Axis
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(checkNode)(lambda node: (isinstance)(node, NodeElement) and boolean(func(node.element)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkElement)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def checkName(func: _coconut.typing.Callable[[Name], T.Any]) -> Axis:  #218 (line in Coconut source)
    """
    checkName :: Boolean b => (Name -> b) -> Axis
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(checkElement)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.elementName) if TYPE_CHECKING else _coconut.operator.attrgetter("elementName")), (func, 0, False)))  #222 (line in Coconut source)


#: anyElement :: Axis
if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkName)  #218 (line in Coconut source)


anyElement: Axis = checkElement(const(True))  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def element(name: _coconut.typing.Union[Name, str]) -> Axis:  #229 (line in Coconut source)
    """
    element :: Name -> Axis
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(checkName)(_coconut_complex_partial(_coconut.operator.eq, {1: name}, 2, ()))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def laxElement(name: str) -> Axis:  #236 (line in Coconut source)
    """
    laxElement :: Text -> Axis
    -- whatever its namespace is, and without regard to case
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(checkName)(lambda found: found.nameLocalName.casefold() == name.casefold())  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laxElement)  #236 (line in Coconut source)


def content(cursor: Cursor) -> T.List[str]:  #244 (line in Coconut source)
    """
    content :: Cursor -> [Text]
    -- the text, if that's what's here (it's usually in a child)
    """  #248 (line in Coconut source)
    return [cursor.node.content,] if (isinstance)(cursor.node, NodeContent) else []  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(content)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _attributes(cursor: Cursor) -> Attributes:  #252 (line in Coconut source)
    if (isinstance)(cursor.node, NodeElement):  #253 (line in Coconut source)
        return cursor.node.element.elementAttributes  #253 (line in Coconut source)
    return _coconut_tail_call_of(Attributes)()  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #252 (line in Coconut source)


def attribute(name: _coconut.typing.Union[Name, str]) -> _coconut.typing.Callable[[Cursor], T.List[str]]:  #256 (line in Coconut source)
    """
    attribute :: Name -> Cursor -> [Text]
    """  #259 (line in Coconut source)
    return lambda cursor: [value for value in [_attributes(cursor).get(name),] if value is not None]  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attribute)  #256 (line in Coconut source)


def laxAttribute(name: str) -> _coconut.typing.Callable[[Cursor], T.List[str]]:  #263 (line in Coconut source)
    """
    laxAttribute :: Text -> Cursor -> [Text]
    """  #266 (line in Coconut source)
    return lambda cursor: [  #267 (line in Coconut source)
        value for key, value in _attributes(cursor).items() if key.nameLocalName.casefold() == name.casefold()]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laxAttribute)  #263 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def hasAttribute(name: _coconut.typing.Union[Name, str]) -> Axis:  #272 (line in Coconut source)
    """
    hasAttribute :: Name -> Axis
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(check)(attribute(name))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttribute)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def attributeIs(name: _coconut.typing.Union[Name, str], value: str) -> Axis:  #279 (line in Coconut source)
    """
    attributeIs :: Name -> Text -> Axis
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(check)(lambda cursor: attribute(name)(cursor) == [value,])  #283 (line in Coconut source)


# Using what was found:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeIs)  #279 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def force(err: Exception, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #289 (line in Coconut source)
    """
    force :: (Exception e, MonadThrow f) => e -> [a] -> f a
    -- the first one, or else throws err
    """  #293 (line in Coconut source)
    if xs:  #294 (line in Coconut source)
        return _coconut_tail_call_of(pure)(xs[0])  #294 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(err)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #289 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def forceM(err: Exception, ms: _coconut.typing.Sequence[T.Any]) -> T.Any:  #297 (line in Coconut source)
    """
    forceM :: (Exception e, MonadThrow f) => e -> [f a] -> f a
    """  #300 (line in Coconut source)
    if ms:  #301 (line in Coconut source)
        return ms[0]  #301 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(err)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceM)  #297 (line in Coconut source)


def _coconut_op_U26_U7c(axis: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #304 (line in Coconut source)
    """
    (&|) :: (Cursor -> [a]) -> (a -> b) -> Cursor -> [b]
    -- does something to everything that's found
    """  #308 (line in Coconut source)
    return lambda cursor: list(map(func, axis(cursor)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U7c)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _coconut_op_U26_U2f(axis: Axis, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #312 (line in Coconut source)
    """
    (&/) :: Axis -> (Cursor -> [a]) -> Cursor -> [a]
    -- goes on with the children of what's found
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(_through)(axis, child, func)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U2f)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _coconut_op_U26_U2f_U2f(axis: Axis, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #320 (line in Coconut source)
    """
    (&//) :: Axis -> (Cursor -> [a]) -> Cursor -> [a]
    -- goes on with everything in what's found
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_through)(axis, descendant, func)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U2f_U2f)  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def _coconut_op_U26_U2e_U2f_U2f(axis: Axis, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #328 (line in Coconut source)
    """
    (&.//) :: Axis -> (Cursor -> [a]) -> Cursor -> [a]
    -- goes on with what's found and everything in it
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_through)(axis, orSelf(descendant), func)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U2e_U2f_U2f)  #328 (line in Coconut source)


def _through(axis: Axis, places: Axis, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #336 (line in Coconut source)
    return lambda cursor: [x for found in axis(cursor) for place in places(found) for x in func(place)]  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #336 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _coconut_op_U24_U7c(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], T.Any]) -> T.Any:  #340 (line in Coconut source)
    """
    ($|) :: Cursor -> (Cursor -> a) -> a
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(func)(cursor)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U7c)  #340 (line in Coconut source)


def _coconut_op_U24_U2f(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> T.List[T.Any]:  #347 (line in Coconut source)
    """
    ($/) :: Cursor -> (Cursor -> [a]) -> [a]
    -- of the children
    """  #351 (line in Coconut source)
    return [x for place in child(cursor) for x in func(place)]  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2f)  #347 (line in Coconut source)


def _coconut_op_U24_U2f_U2f(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> T.List[T.Any]:  #355 (line in Coconut source)
    """
    ($//) :: Cursor -> (Cursor -> [a]) -> [a]
    -- of everything in it
    """  #359 (line in Coconut source)
    return [x for place in descendant(cursor) for x in func(place)]  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2f_U2f)  #355 (line in Coconut source)


def _coconut_op_U24_U2e_U2f_U2f(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> T.List[T.Any]:  #363 (line in Coconut source)
    """
    ($.//) :: Cursor -> (Cursor -> [a]) -> [a]
    -- of it, and everything in it
    """  #367 (line in Coconut source)
    return [x for place in orSelf(descendant)(cursor) for x in func(place)]  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2e_U2f_U2f)  #363 (line in Coconut source)


__all__ = [  #371 (line in Coconut source)
    "Cursor",  #372 (line in Coconut source)
    "fromNode",  #373 (line in Coconut source)
    "fromDocument",  #374 (line in Coconut source)
    "cut",  #375 (line in Coconut source)
    "parent",  #376 (line in Coconut source)
    "child",  #377 (line in Coconut source)
    "node",  #378 (line in Coconut source)
    "precedingSibling",  #379 (line in Coconut source)
    "followingSibling",  #380 (line in Coconut source)
    "ancestor",  #381 (line in Coconut source)
    "descendant",  #382 (line in Coconut source)
    "preceding",  #383 (line in Coconut source)
    "following",  #384 (line in Coconut source)
    "orSelf",  #385 (line in Coconut source)
    "boolean",  #386 (line in Coconut source)
    "check",  #387 (line in Coconut source)
    "checkNode",  #388 (line in Coconut source)
    "checkElement",  #389 (line in Coconut source)
    "checkName",  #390 (line in Coconut source)
    "anyElement",  #391 (line in Coconut source)
    "element",  #392 (line in Coconut source)
    "laxElement",  #393 (line in Coconut source)
    "content",  #394 (line in Coconut source)
    "attribute",  #395 (line in Coconut source)
    "laxAttribute",  #396 (line in Coconut source)
    "hasAttribute",  #397 (line in Coconut source)
    "attributeIs",  #398 (line in Coconut source)
    "force",  #399 (line in Coconut source)
    "forceM", "_coconut_op_U26_U7c", "_coconut_op_U26_U2f", "_coconut_op_U26_U2f_U2f", "_coconut_op_U26_U2e_U2f_U2f", "_coconut_op_U24_U7c", "_coconut_op_U24_U2f", "_coconut_op_U24_U2f_U2f", "_coconut_op_U24_U2e_U2f_U2f",  #400 (line in Coconut source)
    "Axis"]  #409 (line in Coconut source)
