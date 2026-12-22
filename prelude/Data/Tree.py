#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe43b9078

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.util import deriving  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.List[Node[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('rootLabel', 'subForest')  #18 (line in Coconut source)
        def __new__(cls, rootLabel: '_coconut_typevar_A_0', subForest: 'T.List[Node[_coconut_typevar_A_0]]'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def rootLabel(self) -> '_coconut_typevar_A_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def subForest(self) -> 'T.List[Node[_coconut_typevar_A_0]]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.NamedTuple("Node", [("rootLabel", '_coconut_typevar_A_0'), ("subForest", 'T.List[Node[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Node(_coconut_data_fields_Node[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    data Tree a = Node {rootLabel :: a, subForest :: [Tree a]}
    -- Node(x) is a leaf; the subforest is always stored as a list
    """  #22 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('rootLabel', 'subForest')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        rootLabel: _coconut_typevar_A_0  #18 (line in Coconut source)
        subForest: T.List[Node[_coconut_typevar_A_0]]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootLabel, subForest,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    __record_syntax__ = True  #23 (line in Coconut source)

    def __new__(cls, rootLabel: _coconut_typevar_A_0, subForest: _coconut.typing.Iterable[Node[_coconut_typevar_A_0]]=()) -> Node[_coconut_typevar_A_0]:  #25 (line in Coconut source)
        return makedata(cls, rootLabel, list(subForest))  # type: ignore  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #28 (line in Coconut source)
        return _coconut_tail_call_of(flatten)(self)  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Node[_coconut_typevar_B_0]:  #30 (line in Coconut source)
        return _coconut_tail_call_of(foldTree)(lambda x, ts: Node(func(x), ts), self)  #30 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #32 (line in Coconut source)
        return self.rootLabel  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __duplicate__(self) -> Node[Node[_coconut_typevar_A_0]]:  #34 (line in Coconut source)
        """Labels each node with its subtree (the Comonad instance)."""  #35 (line in Coconut source)
        return _coconut_tail_call_of(foldTree)(lambda x, ts: Node(Node(x, [t.rootLabel for t in ts]), ts), self)  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: T.Any) -> Node[T.Any]:  #39 (line in Coconut source)
        return Node(x)  #39 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Node[_coconut_typevar_B_1]]) -> Node[_coconut_typevar_B_1]:  #41 (line in Coconut source)
        _coconut_where_t_0: T.Any = (asTypeOf)(func(self.rootLabel), self)  #43 (line in Coconut source)

        return Node(_coconut_where_t_0.rootLabel, _coconut_where_t_0.subForest + [(bind)(st, func) for st in self.subForest])  #42 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __ap__(self, xs: Node[T.Any]) -> Node[T.Any]:  #45 (line in Coconut source)
        return _coconut_tail_call_of((bind))(self, (lambda f: fmap(f, xs)))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #48 (line in Coconut source)
        from prelude.base.classes import liftA2  #49 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(Node, func(self.rootLabel), traverse(lambda t: t.__traverse__(func), self.subForest))  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rootLabel', 'subForest'))  #50 (line in Coconut source)

deriving("Read")(Node)  #53 (line in Coconut source)

Tree = Node  #55 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    Forest: _coconut.typing.TypeAlias = 'T.List[Node]'  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Forest = _coconut_type_alias('Forest', 'T.List[Node]', _coconut.globals())  #56 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

def rootLabel(t: Node[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #59 (line in Coconut source)
    """
    rootLabel :: Tree a -> a
    """  #62 (line in Coconut source)
    return t.rootLabel  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rootLabel)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #66 (line in Coconut source)

def subForest(t: Node[_coconut_typevar_A_2]) -> T.List[Node[_coconut_typevar_A_2]]:  #66 (line in Coconut source)
    """
    subForest :: Tree a -> [Tree a]
    """  #69 (line in Coconut source)
    return t.subForest  #70 (line in Coconut source)


# Traversals walk an explicit stack (a cons list of pending trees) with
#  iterate, rather than recursing, so very deep trees (e.g. depth-first
#  search trees of long paths) don't overflow Python's stack.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subForest)  #66 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #78 (line in Coconut source)

def _push(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_3]], stack: T.Any) -> T.Any:  #78 (line in Coconut source)
    return reduce(lambda rest, t: (t, rest), trees, stack)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #78 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #82 (line in Coconut source)

def _walk(tree: Node[_coconut_typevar_A_4], children_order: T.Any) -> T.Iterator[Node[_coconut_typevar_A_4]]:  #82 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_push(children_order(t.subForest), rest)) for [t, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #83 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
            _coconut_match_check_0 = False  #83 (line in Coconut source)
            _coconut_match_temp_0 = False  #83 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                t = _coconut_sentinel  #83 (line in Coconut source)
                rest = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #83 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #83 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #83 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #83 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #83 (line in Coconut source)
                    t = _coconut_match_set_name_t  #83 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #83 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #83 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #83 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'iterate((def ((t, rest)) => _push(children_order(t.subForest), rest)), (tree, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
            if _coconut_match_check_0 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('iterate((def ((t, rest)) => _push(children_order(t.subForest), rest)), (tree, ()))', _coconut_match_args)  #83 (line in Coconut source)
            return _coconut_tail_call_of(_push)(children_order(t.subForest), rest)  #83 (line in Coconut source)

    return ((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate((((lambda _coconut_lambda_arg_0: ([(_push(children_order(t.subForest), rest)) for [t, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (tree, ())))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk)  #82 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def preorder(tree: Node[_coconut_typevar_A_5]) -> T.Iterator[Node[_coconut_typevar_A_5]]:  #90 (line in Coconut source)
    """
    The subtrees of tree in preorder (each node before its children, which
    are visited left to right).
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_walk)(tree, reversed)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preorder)  #90 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #98 (line in Coconut source)

def postorder(tree: Node[_coconut_typevar_A_6]) -> T.List[Node[_coconut_typevar_A_6]]:  #98 (line in Coconut source)
    """
    The subtrees of tree in postorder (each node after its children).
    """  #101 (line in Coconut source)
    return ((list)((reversed)((list)(_walk(tree, ident)))))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postorder)  #98 (line in Coconut source)


def _pop(n: int, stack: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #110 (line in Coconut source)
    _coconut_where_stacks_0 = (list)(_coconut_iter_getitem(iterate(_coconut.operator.itemgetter((1)), stack), _coconut.slice(None, n + 1)))  #112 (line in Coconut source)


    return ([s[0] for s in _coconut_where_stacks_0[:n]][::-1], _coconut_where_stacks_0[n])  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop)  #110 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #111 (line in Coconut source)

def _fold_step(func: _coconut.typing.Callable[[_coconut_typevar_A_7, T.List[_coconut_typevar_B_2]], _coconut_typevar_B_2], results: T.Any, t: Node[_coconut_typevar_A_7]) -> T.Any:  #115 (line in Coconut source)
    _coconut_where_children_0, _coconut_where_rest_0 = _pop(len(t.subForest), results)  #117 (line in Coconut source)


    return (func(t.rootLabel, _coconut_where_children_0), _coconut_where_rest_0)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #115 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #116 (line in Coconut source)

def foldTree(func: _coconut.typing.Callable[[_coconut_typevar_A_8, T.List[_coconut_typevar_B_3]], _coconut_typevar_B_3], tree: Node[_coconut_typevar_A_8]) -> _coconut_typevar_B_3:  #120 (line in Coconut source)
    """
    foldTree :: (a -> [b] -> b) -> Tree a -> b
    -- combines each label with its children's results, bottom up
    """  #124 (line in Coconut source)
    return reduce(_coconut_partial(_fold_step, func), postorder(tree), ())[0]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTree)  #120 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #128 (line in Coconut source)

def flatten(tree: Node[_coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #128 (line in Coconut source)
    """
    flatten :: Tree a -> [a]
    -- the labels in preorder
    """  #132 (line in Coconut source)
    return ((list)((map)(((lambda _coconut_obj: _coconut_obj.rootLabel) if TYPE_CHECKING else _coconut.operator.attrgetter("rootLabel")), preorder(tree))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #128 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #140 (line in Coconut source)

def levels(tree: Node[_coconut_typevar_A_10]) -> T.List[T.List[_coconut_typevar_A_10]]:  #140 (line in Coconut source)
    """
    levels :: Tree a -> [[a]]
    -- the labels at each depth, top to bottom
    """  #144 (line in Coconut source)
    return ((list)((map)(lambda ts: [t.rootLabel for t in ts], (takewhile)(bool, iterate(lambda ts: [st for t in ts for st in t.subForest], [tree,])))))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levels)  #140 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #153 (line in Coconut source)

def unfoldTree(func: _coconut.typing.Callable[[_coconut_typevar_B_4], (_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut.typing.Iterable[_coconut_typevar_B_4]])], seed: _coconut_typevar_B_4) -> Node[_coconut_typevar_A_11]:  #153 (line in Coconut source)
    """
    unfoldTree :: (b -> (a, [b])) -> b -> Tree a
    """  #156 (line in Coconut source)
    _coconut_where_label_0, _coconut_where_seeds_0 = func(seed)  #158 (line in Coconut source)


    return Node(_coconut_where_label_0, unfoldForest(func, _coconut_where_seeds_0))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTree)  #153 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #157 (line in Coconut source)

def unfoldForest(func: _coconut.typing.Callable[[_coconut_typevar_B_5], (_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut.typing.Iterable[_coconut_typevar_B_5]])], seeds: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> T.List[Node[_coconut_typevar_A_12]]:  #161 (line in Coconut source)
    """
    unfoldForest :: (b -> (a, [b])) -> [b] -> [Tree a]
    """  #164 (line in Coconut source)
    return [unfoldTree(func, b) for b in seeds]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForest)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def unfoldTreeM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #168 (line in Coconut source)
    """
    unfoldTreeM :: Monad m => (b -> m (a, [b])) -> b -> m (Tree a)
    """  #171 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #172 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        _coconut_match_check_1 = False  #172 (line in Coconut source)
        _coconut_match_temp_2 = False  #172 (line in Coconut source)
        _coconut_match_set_name_label = _coconut_sentinel  #172 (line in Coconut source)
        _coconut_match_set_name_seeds = _coconut_sentinel  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            label = _coconut_sentinel  #172 (line in Coconut source)
            seeds = _coconut_sentinel  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #172 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #172 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #172 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        if _coconut_match_args_len == 1:  #172 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #172 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #172 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #172 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_3[0]  #172 (line in Coconut source)
                _coconut_match_set_name_seeds = _coconut_match_temp_3[1]  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_1 = True  #172 (line in Coconut source)
        if _coconut_match_check_1:  #172 (line in Coconut source)
            if _coconut_match_set_name_label is not _coconut_sentinel:  #172 (line in Coconut source)
                label = _coconut_match_set_name_label  #172 (line in Coconut source)
            if _coconut_match_set_name_seeds is not _coconut_sentinel:  #172 (line in Coconut source)
                seeds = _coconut_match_set_name_seeds  #172 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_2):  #172 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'func(seed) `bind` (def ((label, seeds)) => fmap(Node$(label), unfoldForestM(func, seeds)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)
        if _coconut_match_check_1 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('func(seed) `bind` (def ((label, seeds)) => fmap(Node$(label), unfoldForestM(func, seeds)))', _coconut_match_args)  #172 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(Node, label), unfoldForestM(func, seeds))  #172 (line in Coconut source)

    return _coconut_tail_call_of((bind))(func(seed), (_coconut_lambda_1))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTreeM)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def unfoldForestM(func: _coconut.typing.Callable[[T.Any], T.Any], seeds: _coconut.typing.Iterable[T.Any]) -> T.Any:  #175 (line in Coconut source)
    """
    unfoldForestM :: Monad m => (b -> m (a, [b])) -> [b] -> m [Tree a]
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(_coconut_partial(unfoldTreeM, func), list(seeds))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForestM)  #175 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #182 (line in Coconut source)

def leaves(tree: Node[_coconut_typevar_A_13]) -> T.List[_coconut_typevar_A_13]:  #182 (line in Coconut source)
    """
    leaves :: Tree a -> [a]
    -- the labels of the nodes with no children, left to right
    """  #186 (line in Coconut source)
    return [t.rootLabel for t in preorder(tree) if not t.subForest]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaves)  #182 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #190 (line in Coconut source)

def edges(tree: Node[_coconut_typevar_A_14]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_14, _coconut_typevar_A_14])]:  #190 (line in Coconut source)
    """
    edges :: Tree a -> [(a, a)]
    -- each (parent, child) pair of labels, in preorder
    """  #194 (line in Coconut source)
    return [(t.rootLabel, child.rootLabel) for t in preorder(tree) for child in t.subForest]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #190 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def pathsToRoot(tree: Node[_coconut_typevar_A_15]) -> Node[NonEmpty[_coconut_typevar_A_15]]:  #198 (line in Coconut source)
    """
    pathsToRoot :: Tree a -> Tree (NonEmpty a)
    -- labels each node with the path from it up to the root
    """  #202 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((NonEmpty(t.rootLabel, up), [(child, [t.rootLabel,] + up) for child in t.subForest])) for [t, up] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #203 (line in Coconut source)
    else:  #203 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #203 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
            _coconut_match_check_2 = False  #203 (line in Coconut source)
            _coconut_match_temp_4 = False  #203 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #203 (line in Coconut source)
            _coconut_match_set_name_up = _coconut_sentinel  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                t = _coconut_sentinel  #203 (line in Coconut source)
                up = _coconut_sentinel  #203 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #203 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #203 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #203 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #203 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #203 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #203 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_5[0]  #203 (line in Coconut source)
                    _coconut_match_set_name_up = _coconut_match_temp_5[1]  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_2 = True  #203 (line in Coconut source)
            if _coconut_match_check_2:  #203 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #203 (line in Coconut source)
                    t = _coconut_match_set_name_t  #203 (line in Coconut source)
                if _coconut_match_set_name_up is not _coconut_sentinel:  #203 (line in Coconut source)
                    up = _coconut_match_set_name_up  #203 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_4):  #203 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((t, up)) => (NonEmpty(t.rootLabel, up), [(child, [t.rootLabel] + up) for child in t.subForest])),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
            if _coconut_match_check_2 is False:  #203 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((t, up)) => (NonEmpty(t.rootLabel, up), [(child, [t.rootLabel] + up) for child in t.subForest])),', _coconut_match_args)  #203 (line in Coconut source)
            return (NonEmpty(t.rootLabel, up), [(child, [t.rootLabel,] + up) for child in t.subForest])  #203 (line in Coconut source)

    return _coconut_tail_call_of(unfoldTree)((((lambda _coconut_lambda_arg_0: ([((NonEmpty(t.rootLabel, up), [(child, [t.rootLabel,] + up) for child in t.subForest])) for [t, up] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), (tree, []))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathsToRoot)  #198 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def pathsFromRoot(tree: Node[_coconut_typevar_A_16]) -> Node[NonEmpty[_coconut_typevar_A_16]]:  #209 (line in Coconut source)
    """
    pathsFromRoot :: Tree a -> Tree (NonEmpty a)
    -- labels each node with the path from the root down to it
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(NE.reverse, pathsToRoot(tree))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathsFromRoot)  #209 (line in Coconut source)


def _draw_node(label: str, children: T.List[T.List[str]]) -> T.List[str]:  #217 (line in Coconut source)
    return (label.splitlines() or ["",]) + [line for i, child in enumerate(children) for line in _shift(i == len(children) - 1, child)]  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_node)  #217 (line in Coconut source)


def _shift(last: bool, lines: T.List[str]) -> T.List[str]:  #225 (line in Coconut source)
    _coconut_where_first_0 = "`- " if last else "+- "  #227 (line in Coconut source)
    _coconut_where_rest_1 = "   " if last else "|  "  #228 (line in Coconut source)


    return ["|",] + [_coconut_where_first_0 + lines[0],] + [_coconut_where_rest_1 + line for line in lines[1:]]  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift)  #225 (line in Coconut source)


def drawTree(tree: Node[str]) -> str:  #231 (line in Coconut source)
    """
    drawTree :: Tree String -> String
    -- a 2D ASCII drawing of the tree (use fmap(show, t) for non-strings)
    """  #235 (line in Coconut source)
    return "".join((line + "\n" for line in foldTree(_draw_node, tree)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTree)  #231 (line in Coconut source)


def drawForest(forest: _coconut.typing.Iterable[Node[str]]) -> str:  #239 (line in Coconut source)
    """
    drawForest :: [Tree String] -> String
    """  #242 (line in Coconut source)
    return "".join((drawTree(t) + "\n" for t in forest))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawForest)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def showTree(tree: Node[T.Any]) -> str:  #246 (line in Coconut source)
    """
    showTree(t) == drawTree(fmap(show, t))
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(drawTree)(fmap(show, tree))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTree)  #246 (line in Coconut source)


__all__ = ["Node", "Tree", "Forest", "rootLabel", "subForest", "foldTree", "flatten", "preorder", "postorder", "levels", "leaves", "edges", "pathsToRoot", "pathsFromRoot", "unfoldTree", "unfoldForest", "unfoldTreeM", "unfoldForestM", "drawTree", "drawForest", "showTree"]  #253 (line in Coconut source)
