#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5f4d85fa

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Tree/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Tree: multi-way (rose) trees and forests, from Haskell's containers.

Node(rootLabel, subForest) is shown and read in Haskell's record syntax;
a Forest is a list of trees.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.deriving import Read  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.foldable import sequenceA  #12 (line in Coconut source)
from prelude.base.newtype import Wrapper  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #15 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[Node[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('rootLabel', 'subForest')  #20 (line in Coconut source)
        def __new__(cls, rootLabel: '_coconut_typevar_A_0', subForest: '_coconut.typing.Sequence[Node[_coconut_typevar_A_0]]'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def rootLabel(self) -> '_coconut_typevar_A_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def subForest(self) -> '_coconut.typing.Sequence[Node[_coconut_typevar_A_0]]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.NamedTuple("Node", [("rootLabel", '_coconut_typevar_A_0'), ("subForest", '_coconut.typing.Sequence[Node[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
@deriving(Read)  #19 (line in Coconut source)
class Node(_coconut_data_fields_Node[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    """
    data Tree a = Node {rootLabel :: a, subForest :: [Tree a]}
    -- Node(x) is a leaf; the subforest is always stored as a list
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('rootLabel', 'subForest')  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        rootLabel: _coconut_typevar_A_0  #20 (line in Coconut source)
        subForest: _coconut.typing.Sequence[Node[_coconut_typevar_A_0]]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootLabel, subForest,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    __record_syntax__ = True  #25 (line in Coconut source)

    def __new__(cls, rootLabel: _coconut_typevar_A_0, subForest: _coconut.typing.Iterable[Node[_coconut_typevar_A_0]]=()) -> Node[_coconut_typevar_A_0]:  #27 (line in Coconut source)
        return makedata(cls, rootLabel, list(subForest))  # type: ignore  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #30 (line in Coconut source)
        return _coconut_tail_call_of(flatten)(self)  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __fmap__(  #32 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Node[_coconut_typevar_B_0]:  #33 (line in Coconut source)
        return _coconut_tail_call_of(foldTree)(  #32 (line in Coconut source)
            lambda x, ts: Node(func(x), ts), self)  #33 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #36 (line in Coconut source)
        return self.rootLabel  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __duplicate__(self) -> Node[Node[_coconut_typevar_A_0]]:  #38 (line in Coconut source)
        """Labels each node with its subtree (the Comonad instance)."""  #39 (line in Coconut source)
        return _coconut_tail_call_of(foldTree)(lambda x, ts: Node(Node(x, [t.rootLabel for t in ts]), ts), self)  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __pure__(x: T.Any) -> Node[T.Any]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(Node)(x)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Node[_coconut_typevar_B_1]]) -> Node[_coconut_typevar_B_1]:  #45 (line in Coconut source)
        _coconut_where_t_0: T.Any = (asTypeOf)(func(self.rootLabel), self)  #49 (line in Coconut source)

        return _coconut_tail_call_of(Node)(  #46 (line in Coconut source)
            _coconut_where_t_0.rootLabel, [*_coconut_where_t_0.subForest, *((bind)(st, func) for st in self.subForest)])  #47 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __ap__(self, xs: Node[T.Any]) -> Node[T.Any]:  #51 (line in Coconut source)
        return _coconut_tail_call_of((bind))(self, (lambda f: fmap(f, xs)))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #55 (line in Coconut source)
            Node,  #56 (line in Coconut source)
            func(self.rootLabel),  #57 (line in Coconut source)
            traverse(lambda t: t.__traverse__(func), self.subForest))  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rootLabel', 'subForest'))  #55 (line in Coconut source)

Tree = Node  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields_PostOrder(_coconut.typing.Tuple['Node[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #65 (line in Coconut source)
        __match_args__ = ('unPostOrder',)  #65 (line in Coconut source)
        def __new__(cls, unPostOrder: 'Node[_coconut_typevar_A_1]'):  #65 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def unPostOrder(self) -> 'Node[_coconut_typevar_A_1]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields_PostOrder(_coconut.NamedTuple("PostOrder", [("unPostOrder", 'Node[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class PostOrder(_coconut_data_fields_PostOrder[_coconut_typevar_A_1], Wrapper, _coconut.typing.Generic[_coconut_typevar_A_1]):  #65 (line in Coconut source)
    """
    newtype PostOrder a = PostOrder {unPostOrder :: Tree a}
    -- a tree whose Foldable and Traversable instances visit each node after
    --  its children
    """  #70 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('unPostOrder',)  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        unPostOrder: Node[_coconut_typevar_A_1]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPostOrder,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #65 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #65 (line in Coconut source)
        __iter_getitem__ = None  #65 (line in Coconut source)

    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #71 (line in Coconut source)
        return [t.rootLabel for t in postorder(self.unPostOrder)]  #71 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> PostOrder[_coconut_typevar_B_2]:  #73 (line in Coconut source)
        return PostOrder(  #73 (line in Coconut source)
            self.unPostOrder.__fmap__(func))  #74 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #77 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #78 (line in Coconut source)
            PostOrder,  #79 (line in Coconut source)
            foldTree(  #80 (line in Coconut source)
                lambda x, ts: liftA2(flip(Node), sequenceA(ts), func(x)), self.unPostOrder))  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPostOrder',))  #78 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    Forest = _coconut.TypeAliasType("Forest", '_coconut.typing.Sequence[Node]')  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    Forest = _coconut_type_alias('Forest', '_coconut.typing.Sequence[Node]', _coconut.globals())  #86 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #89 (line in Coconut source)

def rootLabel(t: Node[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #89 (line in Coconut source)
    """
    rootLabel :: Tree a -> a
    """  #92 (line in Coconut source)
    return t.rootLabel  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rootLabel)  #89 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)

def subForest(t: Node[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[Node[_coconut_typevar_A_3]]:  #96 (line in Coconut source)
    """
    subForest :: Tree a -> [Tree a]
    """  #99 (line in Coconut source)
    return t.subForest  #100 (line in Coconut source)


# Traversals walk an explicit stack (a cons list of pending trees) with
#  iterate, rather than recursing, so very deep trees (e.g. depth-first
#  search trees of long paths) don't overflow Python's stack.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subForest)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #108 (line in Coconut source)

def _push(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_4]], stack: T.Any) -> T.Any:  #108 (line in Coconut source)
    return reduce(lambda rest, t: (t, rest), trees, stack)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #108 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #112 (line in Coconut source)

def _walk(tree: Node[_coconut_typevar_A_5], children_order: T.Any) -> T.Iterator[Node[_coconut_typevar_A_5]]:  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_push(children_order(t.subForest), rest)) for [t, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
    else:  #112 (line in Coconut source)
        @_coconut_tco  #112 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #112 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_set_name_t = _coconut.unmatched  #112 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #112 (line in Coconut source)
                t = _coconut.unmatched  #114 (line in Coconut source)
                rest = _coconut.unmatched  #114 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((t, rest))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #112 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((t, rest))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_temp_0[0]  #112 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #112 (line in Coconut source)
            if _coconut_match_kwargs:  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((t, rest))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            t = _coconut_match_set_name_t  #112 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #112 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((t, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
            return _coconut_tail_call_of(_push)(children_order(t.subForest), rest)  #114 (line in Coconut source)

    return ((map)(_coconut.operator.itemgetter((0)),  #117 (line in Coconut source)
        (takewhile)(bool,  #116 (line in Coconut source)
        iterate(  #113 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(_push(children_order(t.subForest), rest)) for [t, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (tree, ())))))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk)  #112 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def preorder(tree: Node[_coconut_typevar_A_6]) -> T.Iterator[Node[_coconut_typevar_A_6]]:  #121 (line in Coconut source)
    """
    The subtrees of tree in preorder (each node before its children, which
    are visited left to right).
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_walk)(tree, reversed)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preorder)  #121 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #129 (line in Coconut source)

def postorder(tree: Node[_coconut_typevar_A_7]) -> T.List[Node[_coconut_typevar_A_7]]:  #129 (line in Coconut source)
    """
    The subtrees of tree in postorder (each node after its children).
    """  #132 (line in Coconut source)
    return (  #133 (line in Coconut source)
        (list)(  #137 (line in Coconut source)
        (reversed)(  #136 (line in Coconut source)
        (list)(  #135 (line in Coconut source)
        _walk(tree, ident)))))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postorder)  #129 (line in Coconut source)


def _pop(n: int, stack: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #141 (line in Coconut source)
    _coconut_where_stacks_0 = (list)(_coconut_iter_getitem(iterate(_coconut.operator.itemgetter((1)), stack), _coconut.slice(None, n + 1)))  #143 (line in Coconut source)


    return ([s[0] for s in _coconut_where_stacks_0[:n]][::-1], _coconut_where_stacks_0[n])  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop)  #141 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #146 (line in Coconut source)

def _fold_step(func: _coconut.typing.Callable[[_coconut_typevar_A_8, T.List[_coconut_typevar_B_3]], _coconut_typevar_B_3], results: T.Any, t: Node[_coconut_typevar_A_8]) -> T.Any:  #146 (line in Coconut source)
    _coconut_where_children_0, _coconut_where_rest_0 = _pop(len(t.subForest), results)  #148 (line in Coconut source)


    return (func(t.rootLabel, _coconut_where_children_0), _coconut_where_rest_0)  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #146 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #151 (line in Coconut source)

def foldTree(func: _coconut.typing.Callable[[_coconut_typevar_A_9, T.List[_coconut_typevar_B_4]], _coconut_typevar_B_4], tree: Node[_coconut_typevar_A_9]) -> _coconut_typevar_B_4:  #151 (line in Coconut source)
    """
    foldTree :: (a -> [b] -> b) -> Tree a -> b
    -- combines each label with its children's results, bottom up
    """  #155 (line in Coconut source)
    return reduce(_coconut_partial(_fold_step, func), postorder(tree), ())[0]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTree)  #151 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #159 (line in Coconut source)

def flatten(tree: Node[_coconut_typevar_A_10]) -> T.List[_coconut_typevar_A_10]:  #159 (line in Coconut source)
    """
    flatten :: Tree a -> [a]
    -- the labels in preorder
    """  #163 (line in Coconut source)
    return (  #164 (line in Coconut source)
        [_coconut_obj.rootLabel for _coconut_obj in  #166 (line in Coconut source)
        preorder(tree)])  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #159 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #171 (line in Coconut source)

def levels(tree: Node[_coconut_typevar_A_11]) -> T.List[T.List[_coconut_typevar_A_11]]:  #171 (line in Coconut source)
    """
    levels :: Tree a -> [[a]]
    -- the labels at each depth, top to bottom
    """  #175 (line in Coconut source)
    return (  #176 (line in Coconut source)
        [[t.rootLabel for t in ts] for ts in  #179 (line in Coconut source)
        (takewhile)(bool,  #178 (line in Coconut source)
        iterate(lambda ts: [st for t in ts for st in t.subForest], [tree,]))])  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levels)  #171 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def unfoldTree(func: _coconut.typing.Callable[[_coconut_typevar_B_5], (_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut.typing.Iterable[_coconut_typevar_B_5]])], seed: _coconut_typevar_B_5) -> Node[_coconut_typevar_A_12]:  #184 (line in Coconut source)
    """
    unfoldTree :: (b -> (a, [b])) -> b -> Tree a
    """  #187 (line in Coconut source)
    _coconut_where_label_0, _coconut_where_seeds_0 = func(seed)  #189 (line in Coconut source)


    return _coconut_tail_call_of(Node)(_coconut_where_label_0, unfoldForest(func, _coconut_where_seeds_0))  #188 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTree)  #184 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #192 (line in Coconut source)

def unfoldForest(func: _coconut.typing.Callable[[_coconut_typevar_B_6], (_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut.typing.Iterable[_coconut_typevar_B_6]])], seeds: _coconut.typing.Iterable[_coconut_typevar_B_6]) -> T.List[Node[_coconut_typevar_A_13]]:  #192 (line in Coconut source)
    """
    unfoldForest :: (b -> (a, [b])) -> [b] -> [Tree a]
    """  #195 (line in Coconut source)
    return [unfoldTree(func, b) for b in seeds]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForest)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def unfoldTreeM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #199 (line in Coconut source)
    """
    unfoldTreeM :: Monad m => (b -> m (a, [b])) -> b -> m (Tree a)
    """  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #203 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_match_set_name_label = _coconut.unmatched  #203 (line in Coconut source)
            _coconut_match_set_name_seeds = _coconut.unmatched  #203 (line in Coconut source)
            label = _coconut.unmatched  #204 (line in Coconut source)
            seeds = _coconut.unmatched  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((label, seeds))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #203 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((label, seeds))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
        _coconut_match_set_name_label = _coconut_match_temp_1[0]  #203 (line in Coconut source)
        _coconut_match_set_name_seeds = _coconut_match_temp_1[1]  #203 (line in Coconut source)
        if _coconut_match_kwargs:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((label, seeds))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
        label = _coconut_match_set_name_label  #203 (line in Coconut source)
        seeds = _coconut_match_set_name_seeds  #203 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #203 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, seeds))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(Node, label), unfoldForestM(func, seeds))  #204 (line in Coconut source)

    return _coconut_tail_call_of((bind))(func(seed), (_coconut_lambda_1))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTreeM)  #199 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def unfoldForestM(func: _coconut.typing.Callable[[T.Any], T.Any], seeds: _coconut.typing.Iterable[T.Any]) -> T.Any:  #208 (line in Coconut source)
    """
    unfoldForestM :: Monad m => (b -> m (a, [b])) -> [b] -> m [Tree a]
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(_coconut_partial(unfoldTreeM, func), list(seeds))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForestM)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def unfoldTreeM_BF(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #215 (line in Coconut source)
    """
    unfoldTreeM_BF :: Monad m => (b -> m (a, [b])) -> b -> m (Tree a)
    -- unfoldTreeM, but running func on the seeds level by level
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), unfoldForestM_BF(func, [seed,]))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTreeM_BF)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def unfoldForestM_BF(func: _coconut.typing.Callable[[T.Any], T.Any], seeds: _coconut.typing.Iterable[T.Any]) -> T.Any:  #223 (line in Coconut source)
    """
    unfoldForestM_BF :: Monad m => (b -> m (a, [b])) -> [b] -> m [Tree a]
    """  #226 (line in Coconut source)
    _coconut_where_level_0 = list(seeds)  #230 (line in Coconut source)


    if _coconut_where_level_0:  #228 (line in Coconut source)
        return _coconut_tail_call_of((bind))(traverse(func, _coconut_where_level_0), (lambda rows: _grow(func, rows)))  #228 (line in Coconut source)
    return _coconut_tail_call_of(pure)([])  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForestM_BF)  #223 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _grow(func: _coconut.typing.Callable[[T.Any], T.Any], rows: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut.typing.Iterable[T.Any]])]) -> T.Any:  #233 (line in Coconut source)
    """Unfolds the next level, and gives each label in rows its share of the trees."""  #234 (line in Coconut source)
    _coconut_where_level_1 = [(x, list(bs)) for x, bs in rows]  #238 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #235 (line in Coconut source)
        _coconut_partial(_adopt, [(x, len(bs)) for x, bs in _coconut_where_level_1]),  #236 (line in Coconut source)
        unfoldForestM_BF(func, [b for _, bs in _coconut_where_level_1 for b in bs]))  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grow)  #233 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #241 (line in Coconut source)

def _adopt(parents: T.List[(_coconut.typing.Tuple[_coconut_typevar_A_14, int])], children: T.List[Node[_coconut_typevar_A_14]]) -> T.List[Node[_coconut_typevar_A_14]]:  #241 (line in Coconut source)
    _coconut_where_ends_0 = scan((_coconut.operator.add), [n for _, n in parents])  #243 (line in Coconut source)


    return [Node(x, children[end - n:end]) for (x, n), end in zip(parents, _coconut_where_ends_0)]  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adopt)  #241 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #246 (line in Coconut source)

def leaves(tree: Node[_coconut_typevar_A_15]) -> T.List[_coconut_typevar_A_15]:  #246 (line in Coconut source)
    """
    leaves :: Tree a -> [a]
    -- the labels of the nodes with no children, left to right
    """  #250 (line in Coconut source)
    return [t.rootLabel for t in preorder(tree) if not t.subForest]  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaves)  #246 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #254 (line in Coconut source)

def edges(tree: Node[_coconut_typevar_A_16]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_16, _coconut_typevar_A_16])]:  #254 (line in Coconut source)
    """
    edges :: Tree a -> [(a, a)]
    -- each (parent, child) pair of labels, in preorder
    """  #258 (line in Coconut source)
    return [(t.rootLabel, child.rootLabel) for t in preorder(tree) for child in t.subForest]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #254 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def pathsToRoot(tree: Node[_coconut_typevar_A_17]) -> Node[NonEmpty[_coconut_typevar_A_17]]:  #262 (line in Coconut source)
    """
    pathsToRoot :: Tree a -> Tree (NonEmpty a)
    -- labels each node with the path from it up to the root
    """  #266 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_lambda_2 = (  #270 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #269 (line in Coconut source)
                    NonEmpty(t.rootLabel, up),  #270 (line in Coconut source)
                    [(child, [t.rootLabel,] + up) for child in t.subForest])) for  #271 (line in Coconut source)
                [t, up] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #269 (line in Coconut source)
    else:  #267 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #267 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_set_name_t = _coconut.unmatched  #267 (line in Coconut source)
                _coconut_match_set_name_up = _coconut.unmatched  #267 (line in Coconut source)
                t = _coconut.unmatched  #267 (line in Coconut source)
                up = _coconut.unmatched  #267 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((t, up))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #267 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((t, up))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_temp_2[0]  #267 (line in Coconut source)
            _coconut_match_set_name_up = _coconut_match_temp_2[1]  #267 (line in Coconut source)
            if _coconut_match_kwargs:  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((t, up))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            t = _coconut_match_set_name_t  #267 (line in Coconut source)
            up = _coconut_match_set_name_up  #267 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #267 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((t, up))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
            return (NonEmpty(t.rootLabel, up),  #270 (line in Coconut source)
                        [(child, [t.rootLabel,] + up) for child in t.subForest])  #271 (line in Coconut source)

    return _coconut_tail_call_of(unfoldTree)(  #267 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((  #269 (line in Coconut source)
                NonEmpty(t.rootLabel, up),  #270 (line in Coconut source)
                [(child, [t.rootLabel,] + up) for child in t.subForest])) for  #271 (line in Coconut source)
            [t, up] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #269 (line in Coconut source)
        (tree, []))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathsToRoot)  #262 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def pathsFromRoot(tree: Node[_coconut_typevar_A_18]) -> Node[NonEmpty[_coconut_typevar_A_18]]:  #278 (line in Coconut source)
    """
    pathsFromRoot :: Tree a -> Tree (NonEmpty a)
    -- labels each node with the path from the root down to it
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(NE.reverse, pathsToRoot(tree))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathsFromRoot)  #278 (line in Coconut source)


def _draw_node(label: str, children: T.List[T.List[str]]) -> T.List[str]:  #286 (line in Coconut source)
    return (label.splitlines() or ["",]) + [  #287 (line in Coconut source)
        line  #288 (line in Coconut source)
        for i, child in enumerate(children)  #289 (line in Coconut source)
        for line in _shift(i == len(children) - 1, child)]  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_node)  #286 (line in Coconut source)


def _shift(last: bool, lines: T.List[str]) -> T.List[str]:  #294 (line in Coconut source)
    _coconut_where_first_0 = "`- " if last else "+- "  #296 (line in Coconut source)
    _coconut_where_rest_1 = "   " if last else "|  "  #297 (line in Coconut source)


    return ["|",] + [_coconut_where_first_0 + lines[0],] + [_coconut_where_rest_1 + line for line in lines[1:]]  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift)  #294 (line in Coconut source)


def drawTree(tree: Node[str]) -> str:  #300 (line in Coconut source)
    """
    drawTree :: Tree String -> String
    -- a 2D ASCII drawing of the tree (use fmap(show, t) for non-strings)
    """  #304 (line in Coconut source)
    return "".join([line + "\n" for line in foldTree(_draw_node, tree)])  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTree)  #300 (line in Coconut source)


def drawForest(forest: _coconut.typing.Iterable[Node[str]]) -> str:  #308 (line in Coconut source)
    """
    drawForest :: [Tree String] -> String
    """  #311 (line in Coconut source)
    return "".join([drawTree(t) + "\n" for t in forest])  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawForest)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def showTree(tree: Node[T.Any]) -> str:  #315 (line in Coconut source)
    """
    showTree(t) == drawTree(fmap(show, t))
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(drawTree)(fmap(show, tree))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTree)  #315 (line in Coconut source)


__all__ = [  #322 (line in Coconut source)
    "Node",  #323 (line in Coconut source)
    "Tree",  #324 (line in Coconut source)
    "Forest",  #325 (line in Coconut source)
    "rootLabel",  #326 (line in Coconut source)
    "subForest",  #327 (line in Coconut source)
    "foldTree",  #328 (line in Coconut source)
    "flatten",  #329 (line in Coconut source)
    "preorder",  #330 (line in Coconut source)
    "postorder",  #331 (line in Coconut source)
    "levels",  #332 (line in Coconut source)
    "leaves",  #333 (line in Coconut source)
    "edges",  #334 (line in Coconut source)
    "pathsToRoot",  #335 (line in Coconut source)
    "pathsFromRoot",  #336 (line in Coconut source)
    "unfoldTree",  #337 (line in Coconut source)
    "unfoldForest",  #338 (line in Coconut source)
    "unfoldTreeM",  #339 (line in Coconut source)
    "unfoldForestM",  #340 (line in Coconut source)
    "drawTree",  #341 (line in Coconut source)
    "drawForest",  #342 (line in Coconut source)
    "showTree",  #343 (line in Coconut source)
    "PostOrder",  #344 (line in Coconut source)
    "unfoldTreeM_BF",  #345 (line in Coconut source)
    "unfoldForestM_BF"]  #346 (line in Coconut source)
