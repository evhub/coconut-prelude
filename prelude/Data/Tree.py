#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x68eef17d

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Data/Tree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Tree: multi-way (rose) trees and forests, from Haskell's containers.

Node(rootLabel, subForest) is shown and read in Haskell's record syntax;
a Forest is a list of trees.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.util import deriving  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.List[Node[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __match_args__ = ('rootLabel', 'subForest')  #16 (line in Coconut source)
        def __new__(cls, rootLabel: '_coconut_typevar_A_0', subForest: 'T.List[Node[_coconut_typevar_A_0]]'):  #16 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def rootLabel(self) -> '_coconut_typevar_A_0':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def subForest(self) -> 'T.List[Node[_coconut_typevar_A_0]]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.NamedTuple("Node", [("rootLabel", '_coconut_typevar_A_0'), ("subForest", 'T.List[Node[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class Node(_coconut_data_fields_Node[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data Tree a = Node {rootLabel :: a, subForest :: [Tree a]}
    -- Node(x) is a leaf; the subforest is always stored as a list
    """  #20 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('rootLabel', 'subForest')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootLabel, subForest,) = _coconut.data_field_getters(2)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    __record_syntax__ = True  #21 (line in Coconut source)

    def __new__(cls, rootLabel: _coconut_typevar_A_0, subForest: _coconut.typing.Iterable[Node[_coconut_typevar_A_0]]=()) -> Node[_coconut_typevar_A_0]:  #23 (line in Coconut source)
        return makedata(cls, rootLabel, list(subForest))  # type: ignore  #24 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #26 (line in Coconut source)
        return flatten(self)  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Node[_coconut_typevar_B_0]:  #28 (line in Coconut source)
        return _coconut_tail_call(foldTree, lambda x, ts: Node(func(x), ts), self)  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def __pure__(x: T.Any) -> Node[T.Any]:  #31 (line in Coconut source)
        return _coconut_tail_call(Node, x)  #31 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Node[_coconut_typevar_B_1]]) -> Node[_coconut_typevar_B_1]:  #33 (line in Coconut source)
        _coconut_where_t_0: T.Any = (asTypeOf)(func(self.rootLabel), self)  #35 (line in Coconut source)

        return Node(_coconut_where_t_0.rootLabel, _coconut_where_t_0.subForest + [(bind)(st, func) for st in self.subForest])  #34 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __ap__(self, xs: Node[T.Any]) -> Node[T.Any]:  #37 (line in Coconut source)
        return _coconut_tail_call((bind), self, (lambda f: fmap(f, xs)))  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #40 (line in Coconut source)
        from prelude.base.classes import liftA2  #41 (line in Coconut source)
        return _coconut_tail_call(liftA2, Node, func(self.rootLabel), traverse(lambda t: t.__traverse__(func), self.subForest))  #42 (line in Coconut source)



deriving("Read")(Node)  #45 (line in Coconut source)

Tree = Node  #47 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    Forest: _coconut.typing.TypeAlias = 'T.List[Node]'  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    Forest = _coconut_type_alias('Forest', 'T.List[Node]', _coconut.globals())  #48 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #51 (line in Coconut source)

def rootLabel(t: Node[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #51 (line in Coconut source)
    """
    rootLabel :: Tree a -> a
    """  #54 (line in Coconut source)
    return t.rootLabel  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rootLabel)  #51 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #58 (line in Coconut source)

def subForest(t: Node[_coconut_typevar_A_2]) -> T.List[Node[_coconut_typevar_A_2]]:  #58 (line in Coconut source)
    """
    subForest :: Tree a -> [Tree a]
    """  #61 (line in Coconut source)
    return t.subForest  #62 (line in Coconut source)


# Traversals walk an explicit stack (a cons list of pending trees) with
#  iterate, rather than recursing, so very deep trees (e.g. depth-first
#  search trees of long paths) don't overflow Python's stack.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subForest)  #58 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #70 (line in Coconut source)

def _push(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_3]], stack: T.Any) -> T.Any:  #70 (line in Coconut source)
    return reduce(lambda rest, t: (t, rest), trees, stack)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #70 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #74 (line in Coconut source)

def _walk(tree: Node[_coconut_typevar_A_4], children_order: T.Any) -> T.Iterator[Node[_coconut_typevar_A_4]]:  #74 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_push(children_order(t.subForest), rest)) for [t, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        @_coconut_tco  #75 (line in Coconut source)
        @_coconut_mark_as_match  #75 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
            _coconut_match_check_0 = False  #75 (line in Coconut source)
            _coconut_match_temp_0 = False  #75 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #75 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                t = _coconut_sentinel  #75 (line in Coconut source)
                rest = _coconut_sentinel  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #75 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #75 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #75 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #75 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #75 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_1[0]  #75 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #75 (line in Coconut source)
                    t = _coconut_match_set_name_t  #75 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #75 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #75 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'iterate((def ((t, rest)) => _push(children_order(t.subForest), rest)), (tree, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
            if _coconut_match_check_0 is False:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('iterate((def ((t, rest)) => _push(children_order(t.subForest), rest)), (tree, ()))', _coconut_match_args)  #75 (line in Coconut source)
            return _coconut_tail_call(_push, children_order(t.subForest), rest)  #75 (line in Coconut source)

    return ((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate((((lambda _coconut_lambda_arg_0: ([(_push(children_order(t.subForest), rest)) for [t, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (tree, ())))))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk)  #74 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def preorder(tree: Node[_coconut_typevar_A_5]) -> T.Iterator[Node[_coconut_typevar_A_5]]:  #82 (line in Coconut source)
    """
    The subtrees of tree in preorder (each node before its children, which
    are visited left to right).
    """  #86 (line in Coconut source)
    return _coconut_tail_call(_walk, tree, reversed)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preorder)  #82 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #90 (line in Coconut source)

def postorder(tree: Node[_coconut_typevar_A_6]) -> T.List[Node[_coconut_typevar_A_6]]:  #90 (line in Coconut source)
    """
    The subtrees of tree in postorder (each node after its children).
    """  #93 (line in Coconut source)
    return ((list)((reversed)((list)(_walk(tree, ident)))))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postorder)  #90 (line in Coconut source)


def _pop(n: int, stack: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #102 (line in Coconut source)
    _coconut_where_stacks_0 = (list)(_coconut_iter_getitem(iterate(_coconut.operator.itemgetter((1)), stack), _coconut.slice(None, n + 1)))  #104 (line in Coconut source)


    return ([s[0] for s in _coconut_where_stacks_0[:n]][::-1], _coconut_where_stacks_0[n])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop)  #102 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #103 (line in Coconut source)

def _fold_step(func: _coconut.typing.Callable[[_coconut_typevar_A_7, T.List[_coconut_typevar_B_2]], _coconut_typevar_B_2], results: T.Any, t: Node[_coconut_typevar_A_7]) -> T.Any:  #107 (line in Coconut source)
    _coconut_where_children_0, _coconut_where_rest_0 = _pop(len(t.subForest), results)  #109 (line in Coconut source)


    return (func(t.rootLabel, _coconut_where_children_0), _coconut_where_rest_0)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #107 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #108 (line in Coconut source)

def foldTree(func: _coconut.typing.Callable[[_coconut_typevar_A_8, T.List[_coconut_typevar_B_3]], _coconut_typevar_B_3], tree: Node[_coconut_typevar_A_8]) -> _coconut_typevar_B_3:  #112 (line in Coconut source)
    """
    foldTree :: (a -> [b] -> b) -> Tree a -> b
    -- combines each label with its children's results, bottom up
    """  #116 (line in Coconut source)
    return reduce(_coconut_partial(_fold_step, func), postorder(tree), ())[0]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTree)  #112 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #120 (line in Coconut source)

def flatten(tree: Node[_coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #120 (line in Coconut source)
    """
    flatten :: Tree a -> [a]
    -- the labels in preorder
    """  #124 (line in Coconut source)
    return ((list)((map)(((lambda _coconut_obj: _coconut_obj.rootLabel) if TYPE_CHECKING else _coconut.operator.attrgetter("rootLabel")), preorder(tree))))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #120 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #132 (line in Coconut source)

def levels(tree: Node[_coconut_typevar_A_10]) -> T.List[T.List[_coconut_typevar_A_10]]:  #132 (line in Coconut source)
    """
    levels :: Tree a -> [[a]]
    -- the labels at each depth, top to bottom
    """  #136 (line in Coconut source)
    return ((list)((map)(lambda ts: [t.rootLabel for t in ts], (takewhile)(bool, iterate(lambda ts: [st for t in ts for st in t.subForest], [tree,])))))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levels)  #132 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #145 (line in Coconut source)

def unfoldTree(func: _coconut.typing.Callable[[_coconut_typevar_B_4], (_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut.typing.Iterable[_coconut_typevar_B_4]])], seed: _coconut_typevar_B_4) -> Node[_coconut_typevar_A_11]:  #145 (line in Coconut source)
    """
    unfoldTree :: (b -> (a, [b])) -> b -> Tree a
    """  #148 (line in Coconut source)
    _coconut_where_label_0, _coconut_where_seeds_0 = func(seed)  #150 (line in Coconut source)


    return Node(_coconut_where_label_0, unfoldForest(func, _coconut_where_seeds_0))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTree)  #145 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #149 (line in Coconut source)

def unfoldForest(func: _coconut.typing.Callable[[_coconut_typevar_B_5], (_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut.typing.Iterable[_coconut_typevar_B_5]])], seeds: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> T.List[Node[_coconut_typevar_A_12]]:  #153 (line in Coconut source)
    """
    unfoldForest :: (b -> (a, [b])) -> [b] -> [Tree a]
    """  #156 (line in Coconut source)
    return [unfoldTree(func, b) for b in seeds]  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForest)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def unfoldTreeM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #160 (line in Coconut source)
    """
    unfoldTreeM :: Monad m => (b -> m (a, [b])) -> b -> m (Tree a)
    """  #163 (line in Coconut source)
    @_coconut_mark_as_match  #164 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        _coconut_match_check_1 = False  #164 (line in Coconut source)
        _coconut_match_temp_2 = False  #164 (line in Coconut source)
        _coconut_match_set_name_label = _coconut_sentinel  #164 (line in Coconut source)
        _coconut_match_set_name_seeds = _coconut_sentinel  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            label = _coconut_sentinel  #164 (line in Coconut source)
            seeds = _coconut_sentinel  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #164 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #164 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #164 (line in Coconut source)
        if _coconut.len(_coconut_match_args) == 1:  #164 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #164 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #164 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #164 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_3[0]  #164 (line in Coconut source)
                _coconut_match_set_name_seeds = _coconut_match_temp_3[1]  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_1 = True  #164 (line in Coconut source)
        if _coconut_match_check_1:  #164 (line in Coconut source)
            if _coconut_match_set_name_label is not _coconut_sentinel:  #164 (line in Coconut source)
                label = _coconut_match_set_name_label  #164 (line in Coconut source)
            if _coconut_match_set_name_seeds is not _coconut_sentinel:  #164 (line in Coconut source)
                seeds = _coconut_match_set_name_seeds  #164 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_2):  #164 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'func(seed) `bind` (def ((label, seeds)) => fmap(Node$(label), unfoldForestM(func, seeds)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
        if _coconut_match_check_1 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('func(seed) `bind` (def ((label, seeds)) => fmap(Node$(label), unfoldForestM(func, seeds)))', _coconut_match_args)  #164 (line in Coconut source)
        return fmap(_coconut_partial(Node, label), unfoldForestM(func, seeds))  #164 (line in Coconut source)

    return _coconut_tail_call((bind), func(seed), (_coconut_lambda_1))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTreeM)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def unfoldForestM(func: _coconut.typing.Callable[[T.Any], T.Any], seeds: _coconut.typing.Iterable[T.Any]) -> T.Any:  #167 (line in Coconut source)
    """
    unfoldForestM :: Monad m => (b -> m (a, [b])) -> [b] -> m [Tree a]
    """  #170 (line in Coconut source)
    return _coconut_tail_call(traverse, _coconut_partial(unfoldTreeM, func), list(seeds))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForestM)  #167 (line in Coconut source)


def _draw_node(label: str, children: T.List[T.List[str]]) -> T.List[str]:  #174 (line in Coconut source)
    return (label.splitlines() or ["",]) + [line for i, child in enumerate(children) for line in _shift(i == len(children) - 1, child)]  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_node)  #174 (line in Coconut source)


def _shift(last: bool, lines: T.List[str]) -> T.List[str]:  #182 (line in Coconut source)
    _coconut_where_first_0 = "`- " if last else "+- "  #184 (line in Coconut source)
    _coconut_where_rest_1 = "   " if last else "|  "  #185 (line in Coconut source)


    return ["|",] + [_coconut_where_first_0 + lines[0],] + [_coconut_where_rest_1 + line for line in lines[1:]]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift)  #182 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def drawTree(tree: Node[str]) -> str:  #188 (line in Coconut source)
    """
    drawTree :: Tree String -> String
    -- a 2D ASCII drawing of the tree (use fmap(show, t) for non-strings)
    """  #192 (line in Coconut source)
    return _coconut_tail_call("".join, (line + "\n" for line in foldTree(_draw_node, tree)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTree)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def drawForest(forest: _coconut.typing.Iterable[Node[str]]) -> str:  #196 (line in Coconut source)
    """
    drawForest :: [Tree String] -> String
    """  #199 (line in Coconut source)
    return _coconut_tail_call("".join, (drawTree(t) + "\n" for t in forest))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawForest)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def showTree(tree: Node[T.Any]) -> str:  #203 (line in Coconut source)
    """
    showTree(t) == drawTree(fmap(show, t))
    """  #206 (line in Coconut source)
    return _coconut_tail_call(drawTree, fmap(show, tree))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTree)  #203 (line in Coconut source)


__all__ = ["Node", "Tree", "Forest", "rootLabel", "subForest", "foldTree", "flatten", "preorder", "postorder", "levels", "unfoldTree", "unfoldForest", "unfoldTreeM", "unfoldForestM", "drawTree", "drawForest", "showTree"]  #210 (line in Coconut source)
