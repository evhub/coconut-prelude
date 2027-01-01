#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45f4718b

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3d_U3e  #21 (line in Coconut source)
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



class Cursor():  #44 (line in Coconut source)
    """
    type Cursor = Generic.Cursor Node
    -- its node is a field; see also parent and child
    """  #48 (line in Coconut source)

    def __init__(  #50 (line in Coconut source)
        self,  #51 (line in Coconut source)
        node: Node,  #52 (line in Coconut source)
        siblings: T.List[Cursor],  #53 (line in Coconut source)
        index: int,  #54 (line in Coconut source)
        parent: Maybe[Cursor]  #55 (line in Coconut source)
        ) -> None:  #56 (line in Coconut source)
        self.node = node  # NOQA (its fields)  #57 (line in Coconut source)
        self._siblings = siblings  # NOQA  #58 (line in Coconut source)
        self._index = index  # NOQA  #59 (line in Coconut source)
        self._parent = parent  # NOQA  #60 (line in Coconut source)
        self._children: _coconut.typing.Optional[T.List[Cursor]] = None  # NOQA (made when they're asked for)  #61 (line in Coconut source)


    def _child(self) -> T.List[Cursor]:  #63 (line in Coconut source)
        if self._children is None:  #64 (line in Coconut source)
            children: T.List[Cursor] = []  #65 (line in Coconut source)
            children.extend((Cursor(node, children, i, Just(self)) for i, node in enumerate(_nodes_in(self.node))))  # NOQA (each has to know the others)  #66 (line in Coconut source)
            self._children = children  # NOQA (made when they're asked for)  #69 (line in Coconut source)
            return children  #70 (line in Coconut source)
        return self._children  #71 (line in Coconut source)


    def __repr__(self) -> str:  #73 (line in Coconut source)
        return f"Cursor @ {self.node!r}"  #73 (line in Coconut source)


    #: type Axis = Cursor -> [Cursor]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    Axis = _coconut.TypeAliasType("Axis", '_coconut.typing.Callable[[Cursor], T.List[Cursor]]')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    Axis = _coconut_type_alias('Axis', '_coconut.typing.Callable[[Cursor], T.List[Cursor]]', _coconut.globals())  #77 (line in Coconut source)



def _nodes_in(node: Node) -> _coconut.typing.Sequence[Node]:  #80 (line in Coconut source)
    return (node.element.elementNodes if (isinstance)(node, NodeElement) else [])  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes_in)  #80 (line in Coconut source)


def fromNode(node: Node) -> Cursor:  #85 (line in Coconut source)
    """
    fromNode :: Node -> Cursor
    """  #88 (line in Coconut source)
    return Cursor(node, [], 0, nothing)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNode)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def fromDocument(document: Document) -> Cursor:  #92 (line in Coconut source)
    """
    fromDocument :: Document -> Cursor
    -- at the root element
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(fromNode)(NodeElement(document.documentRoot))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDocument)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def cut(cursor: Cursor) -> Cursor:  #100 (line in Coconut source)
    """
    cut :: Cursor -> Cursor
    -- forgets what's around it
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(fromNode)(cursor.node)  #105 (line in Coconut source)


# Places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cut)  #100 (line in Coconut source)


def parent(cursor: Cursor) -> T.List[Cursor]:  #111 (line in Coconut source)
    """
    parent :: Axis
    """  #114 (line in Coconut source)
    return [cursor._parent.x,] if (isinstance)(cursor._parent, Just) else []  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parent)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def child(cursor: Cursor) -> T.List[Cursor]:  #118 (line in Coconut source)
    """
    child :: Axis
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(cursor._child)()  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(child)  #118 (line in Coconut source)


def node(cursor: Cursor) -> Node:  #125 (line in Coconut source)
    """
    node :: Cursor -> Node
    """  #128 (line in Coconut source)
    return cursor.node  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(node)  #125 (line in Coconut source)


def precedingSibling(cursor: Cursor) -> T.List[Cursor]:  #132 (line in Coconut source)
    """
    precedingSibling :: Axis
    """  #135 (line in Coconut source)
    return cursor._siblings[:cursor._index]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(precedingSibling)  #132 (line in Coconut source)


def followingSibling(cursor: Cursor) -> T.List[Cursor]:  #139 (line in Coconut source)
    """
    followingSibling :: Axis
    """  #142 (line in Coconut source)
    return cursor._siblings[cursor._index + 1:]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(followingSibling)  #139 (line in Coconut source)


def ancestor(cursor: Cursor) -> T.List[Cursor]:  #146 (line in Coconut source)
    """
    ancestor :: Axis
    -- the closest first
    """  #150 (line in Coconut source)
    return list(  #151 (line in Coconut source)
        unfold(  #152 (line in Coconut source)
            lambda at: (at._parent.x, at._parent.x) if (isinstance)(at._parent, Just) else None,  #153 (line in Coconut source)
            cursor))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ancestor)  #146 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def descendant(cursor: Cursor) -> T.List[Cursor]:  #159 (line in Coconut source)
    """
    descendant :: Axis
    -- in the document's order
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_all_in)(child(cursor))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendant)  #159 (line in Coconut source)


def _all_in(cursors: T.List[Cursor]) -> T.List[Cursor]:  #167 (line in Coconut source)
    """Some cursors, and everything in them, in the document's order."""  #168 (line in Coconut source)
    def _coconut_where_step_0(waiting: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Cursor, T.Any])]:  #170 (line in Coconut source)
        return (waiting[0], _push(child(waiting[0]), waiting[1])) if waiting else None  #171 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Cursor": lambda: Cursor})  #170 (line in Coconut source)


    return list(unfold(_coconut_where_step_0, _push(cursors, ())))  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_in)  #167 (line in Coconut source)


def _push(cursors: T.List[Cursor], rest: T.Any) -> T.Any:  #174 (line in Coconut source)
    return reduce(  #174 (line in Coconut source)
        lambda linked, x: (x, linked), reversed(cursors), rest)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #174 (line in Coconut source)


def preceding(cursor: Cursor) -> T.List[Cursor]:  #179 (line in Coconut source)
    """
    preceding :: Axis
    -- everything that ends before this, the last first
    """  #183 (line in Coconut source)
    return [  #184 (line in Coconut source)
        found  #185 (line in Coconut source)
        for at in orSelf(ancestor)(cursor)  #186 (line in Coconut source)
        for found in reversed(_all_in(precedingSibling(at)))]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preceding)  #179 (line in Coconut source)


def following(cursor: Cursor) -> T.List[Cursor]:  #191 (line in Coconut source)
    """
    following :: Axis
    -- everything that begins after this ends
    """  #195 (line in Coconut source)
    return [found for at in orSelf(ancestor)(cursor) for found in _all_in(followingSibling(at))]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(following)  #191 (line in Coconut source)


def orSelf(axis: Axis) -> Axis:  #199 (line in Coconut source)
    """
    orSelf :: Axis -> Axis
    -- this one, and then the axis's
    """  #203 (line in Coconut source)
    return lambda cursor: [cursor, *axis(cursor)]  #204 (line in Coconut source)


# Checks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orSelf)  #199 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    def boolean(x: T.Any) -> bool:  #210 (line in Coconut source)
        """
    bool :: Boolean a => a -> Bool
    -- a Maybe is true if it's a Just, an Either if it's a Right, and a list
    --  if it isn't empty
    """  #210 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #217 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #217 (line in Coconut source)
            return False  #217 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #218 (line in Coconut source)
            return False  #218 (line in Coconut source)
        _coconut_case_x_0 = x  #219 (line in Coconut source)
        if (isinstance)(_coconut_case_x_0, (Just, bool)):  #219 (line in Coconut source)
            return bool(_coconut_case_x_0) if (_coconut.isinstance)(_coconut_case_x_0, bool) else True  #219 (line in Coconut source)
        return bool(x)  #220 (line in Coconut source)


else:  #210 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #210 (line in Coconut source)
    def boolean(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    bool :: Boolean a => a -> Bool
    -- a Maybe is true if it's a Just, an Either if it's a Right, and a list
    --  if it isn't empty
    """  #210 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_0:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #217 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #217 (line in Coconut source)
                        _coconut_match_check_0 = None  #217 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)

                return False  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #218 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_0 = True  #218 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #218 (line in Coconut source)
                        _coconut_match_check_0 = None  #218 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)

                return False  #218 (line in Coconut source)

        if not _coconut_match_check_0:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_0 = True  #219 (line in Coconut source)
            if _coconut_match_check_0:  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  #219 (line in Coconut source)
                if (isinstance)(x, (Just, bool)):  #219 (line in Coconut source)

                    return bool(x) if (_coconut.isinstance)(x, bool) else True  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_0 = False  #219 (line in Coconut source)

        if not _coconut_match_check_0:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_0 = True  #220 (line in Coconut source)
            if _coconut_match_check_0:  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)

                return bool(x)  #220 (line in Coconut source)



        if not _coconut_match_check_0:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def boolean', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #210 (line in Coconut source)




def check(func: _coconut.typing.Callable[[Cursor], T.Any]) -> Axis:  #223 (line in Coconut source)
    """
    check :: Boolean b => (Cursor -> b) -> Axis
    """  #226 (line in Coconut source)
    return lambda cursor: [cursor,] if boolean(func(cursor)) else []  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def checkNode(func: _coconut.typing.Callable[[Node], T.Any]) -> Axis:  #230 (line in Coconut source)
    """
    checkNode :: Boolean b => (Node -> b) -> Axis
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(check)(_coconut_base_compose(node, (func, 0, False)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkNode)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def checkElement(func: _coconut.typing.Callable[[Element], T.Any]) -> Axis:  #237 (line in Coconut source)
    """
    checkElement :: Boolean b => (Element -> b) -> Axis
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(checkNode)(lambda node: (isinstance)(node, NodeElement) and boolean(func(node.element)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkElement)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def checkName(func: _coconut.typing.Callable[[Name], T.Any]) -> Axis:  #244 (line in Coconut source)
    """
    checkName :: Boolean b => (Name -> b) -> Axis
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(checkElement)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.elementName) if TYPE_CHECKING else _coconut.operator.attrgetter("elementName")), (func, 0, False)))  #248 (line in Coconut source)


#: anyElement :: Axis
if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkName)  #244 (line in Coconut source)


anyElement: Axis = checkElement(const(True))  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def element(name: _coconut.typing.Union[Name, str]) -> Axis:  #255 (line in Coconut source)
    """
    element :: Name -> Axis
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(checkName)(_coconut_complex_partial(_coconut.operator.eq, {1: name}, 2, ()))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def laxElement(name: str) -> Axis:  #262 (line in Coconut source)
    """
    laxElement :: Text -> Axis
    -- whatever its namespace is, and without regard to case
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(checkName)(lambda found: found.nameLocalName.casefold() == name.casefold())  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laxElement)  #262 (line in Coconut source)


def content(cursor: Cursor) -> T.List[str]:  #270 (line in Coconut source)
    """
    content :: Cursor -> [Text]
    -- the text, if that's what's here (it's usually in a child)
    """  #274 (line in Coconut source)
    return [cursor.node.content,] if (isinstance)(cursor.node, NodeContent) else []  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(content)  #270 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _attributes(cursor: Cursor) -> Attributes:  #278 (line in Coconut source)
    if (isinstance)(cursor.node, NodeElement):  #280 (line in Coconut source)
        return cursor.node.element.elementAttributes  #279 (line in Coconut source)
    return _coconut_tail_call_of(Attributes)()  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #278 (line in Coconut source)


def attribute(name: _coconut.typing.Union[Name, str]) -> _coconut.typing.Callable[[Cursor], T.List[str]]:  #285 (line in Coconut source)
    """
    attribute :: Name -> Cursor -> [Text]
    """  #288 (line in Coconut source)
    return lambda cursor: [value for value in [_attributes(cursor).get(name),] if value is not None]  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attribute)  #285 (line in Coconut source)


def laxAttribute(name: str) -> _coconut.typing.Callable[[Cursor], T.List[str]]:  #292 (line in Coconut source)
    """
    laxAttribute :: Text -> Cursor -> [Text]
    """  #295 (line in Coconut source)
    return lambda cursor: [  #296 (line in Coconut source)
        value  #297 (line in Coconut source)
        for key, value in _attributes(cursor).items()  #298 (line in Coconut source)
        if key.nameLocalName.casefold() == name.casefold()]  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laxAttribute)  #292 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def hasAttribute(name: _coconut.typing.Union[Name, str]) -> Axis:  #303 (line in Coconut source)
    """
    hasAttribute :: Name -> Axis
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(check)(attribute(name))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttribute)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def attributeIs(name: _coconut.typing.Union[Name, str], value: str) -> Axis:  #310 (line in Coconut source)
    """
    attributeIs :: Name -> Text -> Axis
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(check)(lambda cursor: attribute(name)(cursor) == [value,])  #314 (line in Coconut source)


# Using what was found:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeIs)  #310 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def force(err: Exception, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #320 (line in Coconut source)
    """
    force :: (Exception e, MonadThrow f) => e -> [a] -> f a
    -- the first one, or else throws err
    """  #324 (line in Coconut source)
    if xs:  #325 (line in Coconut source)
        return _coconut_tail_call_of(pure)(xs[0])  #325 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(err)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def forceM(err: Exception, ms: _coconut.typing.Sequence[T.Any]) -> T.Any:  #328 (line in Coconut source)
    """
    forceM :: (Exception e, MonadThrow f) => e -> [f a] -> f a
    """  #331 (line in Coconut source)
    if ms:  #332 (line in Coconut source)
        return ms[0]  #332 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(err)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceM)  #328 (line in Coconut source)


def _coconut_op_U26_U7c(axis: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #335 (line in Coconut source)
    """
    (&|) :: (Cursor -> [a]) -> (a -> b) -> Cursor -> [b]
    -- does something to everything that's found
    """  #339 (line in Coconut source)
    return lambda cursor: list(map(func, axis(cursor)))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U7c)  #335 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def _coconut_op_U26_U2f(axis: Axis, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #343 (line in Coconut source)
    """
    (&/) :: Axis -> (Cursor -> [a]) -> Cursor -> [a]
    -- goes on with the children of what's found
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_through)(axis, child, func)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U2f)  #343 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _coconut_op_U26_U2f_U2f(axis: Axis, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #351 (line in Coconut source)
    """
    (&//) :: Axis -> (Cursor -> [a]) -> Cursor -> [a]
    -- goes on with everything in what's found
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(_through)(axis, descendant, func)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U2f_U2f)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _coconut_op_U26_U2e_U2f_U2f(axis: Axis, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (_coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #359 (line in Coconut source)
    """
    (&.//) :: Axis -> (Cursor -> [a]) -> Cursor -> [a]
    -- goes on with what's found and everything in it
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(_through)(axis, orSelf(descendant), func)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U2e_U2f_U2f)  #359 (line in Coconut source)


def _through(  #367 (line in Coconut source)
    axis: Axis,  #368 (line in Coconut source)
    places: Axis,  #369 (line in Coconut source)
    func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> (  #370 (line in Coconut source)
    _coconut.typing.Callable[[Cursor], T.List[T.Any]]):  #371 (line in Coconut source)
    return lambda cursor: [  #372 (line in Coconut source)
        x for found in axis(cursor) for place in places(found) for x in func(place)]  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #367 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def _coconut_op_U24_U7c(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], T.Any]) -> T.Any:  #377 (line in Coconut source)
    """
    ($|) :: Cursor -> (Cursor -> a) -> a
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(func)(cursor)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U7c)  #377 (line in Coconut source)


def _coconut_op_U24_U2f(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> T.List[T.Any]:  #384 (line in Coconut source)
    """
    ($/) :: Cursor -> (Cursor -> [a]) -> [a]
    -- of the children
    """  #388 (line in Coconut source)
    return [x for place in child(cursor) for x in func(place)]  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2f)  #384 (line in Coconut source)


def _coconut_op_U24_U2f_U2f(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> T.List[T.Any]:  #392 (line in Coconut source)
    """
    ($//) :: Cursor -> (Cursor -> [a]) -> [a]
    -- of everything in it
    """  #396 (line in Coconut source)
    return [x for place in descendant(cursor) for x in func(place)]  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2f_U2f)  #392 (line in Coconut source)


def _coconut_op_U24_U2e_U2f_U2f(cursor: Cursor, func: _coconut.typing.Callable[[Cursor], _coconut.typing.Iterable[T.Any]]) -> T.List[T.Any]:  #400 (line in Coconut source)
    """
    ($.//) :: Cursor -> (Cursor -> [a]) -> [a]
    -- of it, and everything in it
    """  #404 (line in Coconut source)
    return [x for place in orSelf(descendant)(cursor) for x in func(place)]  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2e_U2f_U2f)  #400 (line in Coconut source)


__all__ = [  #408 (line in Coconut source)
    "Cursor",  #409 (line in Coconut source)
    "fromNode",  #410 (line in Coconut source)
    "fromDocument",  #411 (line in Coconut source)
    "cut",  #412 (line in Coconut source)
    "parent",  #413 (line in Coconut source)
    "child",  #414 (line in Coconut source)
    "node",  #415 (line in Coconut source)
    "precedingSibling",  #416 (line in Coconut source)
    "followingSibling",  #417 (line in Coconut source)
    "ancestor",  #418 (line in Coconut source)
    "descendant",  #419 (line in Coconut source)
    "preceding",  #420 (line in Coconut source)
    "following",  #421 (line in Coconut source)
    "orSelf",  #422 (line in Coconut source)
    "boolean",  #423 (line in Coconut source)
    "check",  #424 (line in Coconut source)
    "checkNode",  #425 (line in Coconut source)
    "checkElement",  #426 (line in Coconut source)
    "checkName",  #427 (line in Coconut source)
    "anyElement",  #428 (line in Coconut source)
    "element",  #429 (line in Coconut source)
    "laxElement",  #430 (line in Coconut source)
    "content",  #431 (line in Coconut source)
    "attribute",  #432 (line in Coconut source)
    "laxAttribute",  #433 (line in Coconut source)
    "hasAttribute",  #434 (line in Coconut source)
    "attributeIs",  #435 (line in Coconut source)
    "force",  #436 (line in Coconut source)
    "forceM", "_coconut_op_U26_U7c", "_coconut_op_U26_U2f", "_coconut_op_U26_U2f_U2f", "_coconut_op_U26_U2e_U2f_U2f", "_coconut_op_U24_U7c", "_coconut_op_U24_U2f", "_coconut_op_U24_U2f_U2f", "_coconut_op_U24_U2e_U2f_U2f",  #437 (line in Coconut source)
    "Axis", "_coconut_op_U3e_U3d_U3e"]  #446 (line in Coconut source)
