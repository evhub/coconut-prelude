#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5cd58414

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Layout/Tree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Layout.Tree (the diagrams-contrib package): where to draw the
nodes of a tree.

    from prelude.Data.Tree import Node
    from prelude.Diagrams.Prelude import *
    from prelude.Diagrams.Prelude import operator ~~
    from prelude.Diagrams.TwoD.Layout.Tree import SLOpts, renderTree, symmLayout_

    t = Node("A", [Node("B", []), Node("C", [Node("D", []), Node("E", [])])])
    d = renderTree(
        name => atop(text(name), circle(0.6) |> fc$(white)),
        (~~),
        symmLayout_(SLOpts(slHSep=2, slVSep=2), t),
    )

A layout is the same tree with a point beside each label, which renderTree
draws. symmLayout puts every node in the middle above its children, with trees
beside each other as close as they fit; symmLayoutBin is for binary trees,
where a child that's alone is left or right of its parent; uniqueXLayout gives
every node a column of its own; radialLayout goes around the root; and
forceLayoutTree improves any of them, by letting springs and charges move the
nodes sideways.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)
import math as _math  #27 (line in Coconut source)

from prelude.base.classes import fmap  #29 (line in Coconut source)
from prelude.base.classes import mconcat  #29 (line in Coconut source)
from prelude.base.deriving import deriving  #30 (line in Coconut source)
from prelude.base.deriving import Foldable  #30 (line in Coconut source)
from prelude.base.deriving import Functor  #30 (line in Coconut source)
from prelude.base.deriving import Ord  #30 (line in Coconut source)
from prelude.base.deriving import Read  #30 (line in Coconut source)
from prelude.base.deriving import Traversable  #30 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #31 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #33 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #34 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #35 (line in Coconut source)
from prelude.Data.Tree import foldTree  #36 (line in Coconut source)
from prelude.Data.Tree import levels  #36 (line in Coconut source)
from prelude.Data.Tree import Node  #36 (line in Coconut source)
from prelude.Data.Tree import unfoldTree  #36 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveTo  #37 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #38 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import alignT  #40 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import centerX  #40 (line in Coconut source)
from prelude.Linear.Affine import P  #41 (line in Coconut source)
from prelude.Linear.Affine import Point  #41 (line in Coconut source)
from prelude.Linear.V2 import V2  #42 (line in Coconut source)
from prelude.Physics.ForceLayout import coulombForce  #43 (line in Coconut source)
from prelude.Physics.ForceLayout import Ensemble  #43 (line in Coconut source)
from prelude.Physics.ForceLayout import FLOpts  #43 (line in Coconut source)
from prelude.Physics.ForceLayout import forceLayout  #43 (line in Coconut source)
from prelude.Physics.ForceLayout import ForceLayoutOpts  #43 (line in Coconut source)
from prelude.Physics.ForceLayout import hookeForce  #43 (line in Coconut source)
from prelude.Physics.ForceLayout import initParticle  #43 (line in Coconut source)
from prelude.Physics.ForceLayout import PID  #43 (line in Coconut source)


# binary trees:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_type_first_BTree(_coconut.type_first['BTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #59 (line in Coconut source)
@deriving(Ord, Read, Functor, Foldable, Traversable)  #58 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('BTree'))  #59 (line in Coconut source)
class _coconut_union_BTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
    """
    data BTree a = Empty | BNode a (BTree a) (BTree a)
    """  #62 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_BTree[_coconut.typing.Any]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BTree[_coconut.typing.Any]]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Empty', 'BNode')  #59 (line in Coconut source)
class Empty(_coconut_union_BTree[_coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_tuple_BNode(_coconut.typing.Tuple['_coconut_typevar_A_0', 'BTree[_coconut_typevar_A_0]', 'BTree[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        pass  #64 (line in Coconut source)
    class _coconut_data_fields_BNode(_coconut_type_first_BTree, _coconut_data_tuple_BNode[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __match_args__ = ('label', 'left', 'right')  #64 (line in Coconut source)
        def __new__(cls, label: '_coconut_typevar_A_0', left: 'BTree[_coconut_typevar_A_0]', right: 'BTree[_coconut_typevar_A_0]'):  #64 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def label(self) -> '_coconut_typevar_A_0':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def left(self) -> 'BTree[_coconut_typevar_A_0]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def right(self) -> 'BTree[_coconut_typevar_A_0]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_BNode(_coconut.NamedTuple("BNode", [("label", '_coconut_typevar_A_0'), ("left", 'BTree[_coconut_typevar_A_0]'), ("right", 'BTree[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class BNode(_coconut_union_BTree[_coconut_typevar_A_0], _coconut_data_fields_BNode[_coconut_typevar_A_0], _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('label', 'left', 'right')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        label: _coconut_typevar_A_0  #64 (line in Coconut source)
        left: BTree[_coconut_typevar_A_0]  #64 (line in Coconut source)
        right: BTree[_coconut_typevar_A_0]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, left, right,) = _coconut.data_field_getters(3)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'left', 'right'))  #64 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    _coconut_never_type_BTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_BNode[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #59 (line in Coconut source)
    BTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_BTree, Empty[_coconut_typevar_A_0], BNode[_coconut_typevar_A_0]]  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_BTree.__union_variants__ = (Empty, BNode)  #59 (line in Coconut source)
    _coconut_union_BTree.__union__ = _coconut_union_BTree  #59 (line in Coconut source)
    BTree = _coconut_union_BTree  #59 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)

def leaf(x: _coconut_typevar_A_1) -> BTree[_coconut_typevar_A_1]:  #67 (line in Coconut source)
    """
    leaf :: a -> BTree a
    """  #70 (line in Coconut source)
    return BNode(x, Empty(), Empty())  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaf)  #67 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #74 (line in Coconut source)

def uniqueXLayout(  #74 (line in Coconut source)
    cSep: float,  #75 (line in Coconut source)
    lSep: float,  #76 (line in Coconut source)
    t: BTree[_coconut_typevar_A_2]  #77 (line in Coconut source)
    ) -> Maybe[Node[(_coconut.typing.Tuple[_coconut_typevar_A_2, Point])]]:  #78 (line in Coconut source)
    """
    uniqueXLayout :: n -> n -> BTree a -> Maybe (Tree (a, P2 n))
    -- each node in its own column, in order, where columns are cSep apart and
    --  levels lSep. There's Nothing for an empty tree
    """  #83 (line in Coconut source)
    return _columns(cSep, -lSep, t, 0, 0)[0]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqueXLayout)  #74 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    def _columns(cSep: float, lSep: float, t: BTree[T.Any], level: int, column: int) -> (_coconut.typing.Tuple[Maybe[Node[(_coconut.typing.Tuple[T.Any, Point])]], int]):  #87 (line in Coconut source)
        """A layout from some level and column on, and the next column after it."""  #87 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #87 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, BNode):  #87 (line in Coconut source)
                pass  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                _coconut.match_must_be_total(t)  #87 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #96 (line in Coconut source)
            return (Nothing(), column)  #96 (line in Coconut source)
        if _coconut.isinstance(t, BNode):  #97 (line in Coconut source)
            x = t.label  #97 (line in Coconut source)
            l = t.left  #97 (line in Coconut source)
            r = t.right  #97 (line in Coconut source)
            left, mine = _columns(cSep, lSep, l, level + 1, column)  #98 (line in Coconut source)
            right, after = _columns(cSep, lSep, r, level + 1, mine + 1)  #99 (line in Coconut source)
            place = P(V2(mine * cSep, level * lSep))  #100 (line in Coconut source)
            return (Just(Node((x, place), _trees([left, right]))), after)  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    @_coconut_match_params('3 cSep, lSep, t, level, column', {"cSep": 'float', "lSep": 'float', "t": 'BTree[T.Any]', "level": 'int', "column": 'int', "return": '(_coconut.typing.Tuple[Maybe[Node[(_coconut.typing.Tuple[T.Any, Point])]], int])'})  #87 (line in Coconut source)
    def _columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """A layout from some level and column on, and the next column after it."""  #87 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("column" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #96 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("column")  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Empty):  #96 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Empty, 'Empty', 0)  #96 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_1  #96 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                column = _coconut_match_set_name_column  #96 (line in Coconut source)

                return (Nothing(), column)  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("cSep" not in _coconut_match_kwargs) and ("lSep" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("column" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_set_name_cSep = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_set_name_lSep = _coconut_match_args[1]  #97 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #97 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("level")  #97 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("column")  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, BNode):  #97 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_3, BNode, 'BNode', 3)  #97 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_4  #97 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_5  #97 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_6[1]  #97 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_6[2]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                cSep = _coconut_match_set_name_cSep  #97 (line in Coconut source)
                lSep = _coconut_match_set_name_lSep  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)
                l = _coconut_match_set_name_l  #97 (line in Coconut source)
                r = _coconut_match_set_name_r  #97 (line in Coconut source)
                level = _coconut_match_set_name_level  #97 (line in Coconut source)
                column = _coconut_match_set_name_column  #97 (line in Coconut source)

                left, mine = _columns(cSep, lSep, l, level + 1, column)  #98 (line in Coconut source)
                right, after = _columns(cSep, lSep, r, level + 1, mine + 1)  #99 (line in Coconut source)
                place = P(V2(mine * cSep, level * lSep))  #100 (line in Coconut source)
                return (Just(Node((x, place), _trees([left, right]))), after)  #101 (line in Coconut source)



        if _coconut_match_check_0 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _columns', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




def _trees(ts: _coconut.typing.Iterable[Maybe[T.Any]]) -> T.List[T.Any]:  #104 (line in Coconut source)
    return [fromJust(t) for t in ts if (isinstance)(t, Just)]  #105 (line in Coconut source)


# layouts where parents are in the middle, which is Andrew Kennedy's algorithm
#  from "Drawing Trees" (1996). Trees have places relative to their parents', and
#  a tree's extent is how far left and right it reaches at each of its levels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trees)  #104 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    _Extent = _coconut.TypeAliasType("_Extent", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]')  # type: _coconut.typing.TypeAlias  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    _Extent = _coconut_type_alias('_Extent', '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', _coconut.globals())  #114 (line in Coconut source)



def _shifted(x: float, extent: _Extent) -> _Extent:  #117 (line in Coconut source)
    return [(p + x, q + x) for p, q in extent]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #117 (line in Coconut source)


def _merged(xs: _Extent, ys: _Extent) -> _Extent:  #120 (line in Coconut source)
    """The extent of two trees, the first of which is on the left."""  #121 (line in Coconut source)
    shared = min(len(xs), len(ys))  #122 (line in Coconut source)
    return [(p, q) for (p, _), (_, q) in zip(xs, ys)] + [*xs[shared:], *ys[shared:]]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #120 (line in Coconut source)


def _fitted(hSep: float, extents: _coconut.typing.Iterable[_Extent]) -> T.List[float]:  #126 (line in Coconut source)
    """Places for trees from left to right, each as far left as it fits."""  #127 (line in Coconut source)

    def fit(done: _Extent, extent: _Extent) -> (_coconut.typing.Tuple[_Extent, float]):  #129 (line in Coconut source)
        x = max([0, *(p - q + hSep for (_, p), (q, _) in zip(done, extent))])  #130 (line in Coconut source)
        return (_merged(done, _shifted(x, extent)), x)  #131 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fit, None, lambda: {"_Extent": lambda: _Extent, "_coconut": lambda: _coconut, "float": lambda: float})  #129 (line in Coconut source)


    return mapAccumL(fit, [], list(extents))[1]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fitted)  #126 (line in Coconut source)


def _places(hSep: float, extents: T.List[_Extent]) -> T.List[float]:  #136 (line in Coconut source)
    """Places for trees, which are between those from the left and the right."""  #137 (line in Coconut source)
    flipped = [[(-q, -p) for p, q in extent] for extent in reversed(extents)]  #138 (line in Coconut source)
    from_right = [-x for x in reversed(_fitted(hSep, flipped))]  #139 (line in Coconut source)
    return [(x + y) / 2 for x, y in zip(_fitted(hSep, extents), from_right)]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #136 (line in Coconut source)


class SLOpts(_coconut.NamedTuple("SLOpts", [("slHSep", 'float'), ("slVSep", 'float'), ("slWidth", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[float, float])]'), ("slHeight", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[float, float])]')])):  #143 (line in Coconut source)
    """
    data SymmLayoutOpts n a = SLOpts {_slHSep :: n, _slVSep :: n, _slWidth :: a -> (n, n), _slHeight :: a -> (n, n)}
    -- how much room there is between nodes at least, sideways and between
    --  levels, and how far each node reaches: left and right of its origin,
    --  and below and above it (slHeight=extentY of its diagram, for example)
    """  #154 (line in Coconut source)

    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('slHSep', 'slVSep', 'slWidth', 'slHeight')  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        slHSep: float  #143 (line in Coconut source)
        slVSep: float  #143 (line in Coconut source)
        slWidth: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[float, float])]  #143 (line in Coconut source)
        slHeight: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[float, float])]  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slHSep, slVSep, slWidth, slHeight,) = _coconut.data_field_getters(4)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    def __new__(cls,  #143 (line in Coconut source)
        slHSep: float=1,  #144 (line in Coconut source)
        slVSep: float=1,  #145 (line in Coconut source)
        slWidth: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[float, float])]=const((0, 0)),  #146 (line in Coconut source)
        slHeight: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[float, float])]=const((0, 0))):  #147 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (slHSep, slVSep, slWidth, slHeight))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #143 (line in Coconut source)
        _field_defaults = {"slHSep": __new__.__defaults__[0], "slVSep": __new__.__defaults__[1], "slWidth": __new__.__defaults__[2], "slHeight": __new__.__defaults__[3]}  #143 (line in Coconut source)

    @staticmethod  #156 (line in Coconut source)
    def __def__() -> SLOpts:  #157 (line in Coconut source)
        return SLOpts()  #157 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slHSep', 'slVSep', 'slWidth', 'slHeight'))  #157 (line in Coconut source)

if TYPE_CHECKING:  #160 (line in Coconut source)
    SymmLayoutOpts = _coconut.TypeAliasType("SymmLayoutOpts", 'SLOpts')  # type: _coconut.typing.TypeAlias  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    SymmLayoutOpts = _coconut_type_alias('SymmLayoutOpts', 'SLOpts', _coconut.globals())  #160 (line in Coconut source)



@_coconut_tco  #163 (line in Coconut source)
def _field(name: str) -> Lens:  #163 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #163 (line in Coconut source)
        lambda opts: getattr(opts, name), lambda opts, x: opts._replace(**{name: x}))  #164 (line in Coconut source)


#: slHSep, slVSep :: Lens' (SymmLayoutOpts n a) n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #163 (line in Coconut source)


slHSep = _field("slHSep")  #169 (line in Coconut source)
slVSep = _field("slVSep")  #170 (line in Coconut source)

#: slWidth, slHeight :: Lens' (SymmLayoutOpts n a) (a -> (n, n))
slWidth = _field("slWidth")  #173 (line in Coconut source)
slHeight = _field("slHeight")  #174 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _moved(x: float, t: Node[(_coconut.typing.Tuple[T.Any, float])]) -> Node[(_coconut.typing.Tuple[T.Any, float])]:  #177 (line in Coconut source)
    _coconut_where_label_0, _coconut_where_at_0 = t.rootLabel  #179 (line in Coconut source)


    return _coconut_tail_call_of(Node)((_coconut_where_label_0, _coconut_where_at_0 + x), t.subForest)  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #177 (line in Coconut source)


def _above(  #182 (line in Coconut source)
    opts: SymmLayoutOpts,  #183 (line in Coconut source)
    label: T.Any,  #184 (line in Coconut source)
    places: _coconut.typing.Sequence[float],  #185 (line in Coconut source)
    trees: _coconut.typing.Sequence[T.Any],  #186 (line in Coconut source)
    extents: _coconut.typing.Sequence[_Extent]) -> (  #187 (line in Coconut source)
    _coconut.typing.Tuple[Node[(_coconut.typing.Tuple[T.Any, float])], _Extent]):  #188 (line in Coconut source)
    """A node, with trees below it that are at some places."""  #189 (line in Coconut source)
    below = reduce(_merged, map(_shifted, places, extents), [])  #190 (line in Coconut source)
    return (  #191 (line in Coconut source)
        Node((label, 0), [_moved(x, t) for x, t in zip(places, trees) if t is not None]),  #192 (line in Coconut source)
        [opts.slWidth(label), *below])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_above)  #182 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _absolute(opts: SymmLayoutOpts, tree: Node[(_coconut.typing.Tuple[T.Any, float])]) -> Node[(_coconut.typing.Tuple[T.Any, Point])]:  #197 (line in Coconut source)
    """Changes places from relative to each parent's into points."""  #198 (line in Coconut source)

    def below(seed: T.Any) -> T.Any:  #200 (line in Coconut source)
        t, middle, y = seed  #201 (line in Coconut source)
        label, at = t.rootLabel  #202 (line in Coconut source)
        above = max((opts.slHeight(x.rootLabel[0])[1] for x in t.subForest), default=0)  #203 (line in Coconut source)
        down = above - opts.slHeight(label)[0] + opts.slVSep  #204 (line in Coconut source)
        return (  #205 (line in Coconut source)
            (label, P(V2(middle + at, y))),  #206 (line in Coconut source)
            [(x, middle + at, y - down) for x in t.subForest])  #207 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(below, None, lambda: {"T": lambda: T})  #200 (line in Coconut source)


    return _coconut_tail_call_of(unfoldTree)(below, (tree, 0, 0))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_absolute)  #197 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def symmLayout(t: Node[_coconut_typevar_A_3]) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_3, Point])]:  #213 (line in Coconut source)
    """
    symmLayout :: Tree a -> Tree (a, P2 n)
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(symmLayout_)(SLOpts(), t)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmLayout)  #213 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def symmLayout_(opts: SymmLayoutOpts, t: Node[_coconut_typevar_A_4]) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_4, Point])]:  #220 (line in Coconut source)
    """
    symmLayout' :: SymmLayoutOpts n a -> Tree a -> Tree (a, P2 n)
    """  #223 (line in Coconut source)

    @_coconut_tco  #225 (line in Coconut source)
    def above(label: T.Any, results: T.Any) -> T.Any:  #225 (line in Coconut source)
        trees, extents = zip(*results) if results else ((), ())  #226 (line in Coconut source)
        return _coconut_tail_call_of(_above)(opts, label, _places(opts.slHSep, list(extents)), trees, extents)  #227 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(above, None, lambda: {"T": lambda: T})  #225 (line in Coconut source)


    return _coconut_tail_call_of(_absolute)(opts, foldTree(above, t)[0])  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmLayout_)  #220 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def symmLayoutBin(t: BTree[_coconut_typevar_A_5]) -> Maybe[Node[(_coconut.typing.Tuple[_coconut_typevar_A_5, Point])]]:  #232 (line in Coconut source)
    """
    symmLayoutBin :: BTree a -> Maybe (Tree (a, P2 n))
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(symmLayoutBin_)(SLOpts(), t)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmLayoutBin)  #232 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def symmLayoutBin_(opts: SymmLayoutOpts, t: BTree[_coconut_typevar_A_6]) -> Maybe[Node[(_coconut.typing.Tuple[_coconut_typevar_A_6, Point])]]:  #239 (line in Coconut source)
    """
    symmLayoutBin' :: SymmLayoutOpts n a -> BTree a -> Maybe (Tree (a, P2 n))
    """  #242 (line in Coconut source)
    tree, _ = _binary(opts, t)  #243 (line in Coconut source)
    if tree is None:  #244 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #244 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_absolute(opts, tree))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmLayoutBin_)  #239 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    def _binary(opts: SymmLayoutOpts, t: BTree[T.Any]) -> (_coconut.typing.Tuple[_coconut.typing.Optional[(Node[(_coconut.typing.Tuple[T.Any, float])])], _Extent]):  #247 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #247 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, BNode):  #247 (line in Coconut source)
                pass  #247 (line in Coconut source)
            else:  #247 (line in Coconut source)
                _coconut.match_must_be_total(t)  #247 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #249 (line in Coconut source)
            return (None, [])  #249 (line in Coconut source)
        if _coconut.isinstance(t, BNode):  #250 (line in Coconut source)
            x = t.label  #250 (line in Coconut source)
            l = t.left  #250 (line in Coconut source)
            r = t.right  #250 (line in Coconut source)
            left, reach_left = _binary(opts, l)  #251 (line in Coconut source)
            right, reach_right = _binary(opts, r)  #252 (line in Coconut source)
            half = opts.slHSep / 2  #253 (line in Coconut source)
            places = (  #254 (line in Coconut source)
                [0, half]  #255 (line in Coconut source)
                if left is None  #256 (line in Coconut source)
                else [-half, 0]  #257 (line in Coconut source)
                if right is None  #258 (line in Coconut source)
                else _places(opts.slHSep, [reach_left, reach_right]))  #259 (line in Coconut source)
            return _above(opts, x, places, [left, right], [reach_left, reach_right])  #261 (line in Coconut source)


        # layouts from a simulation:


        raise _coconut.NotImplementedError  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    @_coconut_match_params('2 opts, t', {"opts": 'SymmLayoutOpts', "t": 'BTree[T.Any]', "return": '(_coconut.typing.Tuple[_coconut.typing.Optional[(Node[(_coconut.typing.Tuple[T.Any, float])])], _Extent])'})  #247 (line in Coconut source)
    def _binary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        if not _coconut_match_check_1:  #249 (line in Coconut source)
            if _coconut_match_args_len == 2:  #249 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Empty):  #249 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Empty, 'Empty', 0)  #249 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_1 = True  #249 (line in Coconut source)
            if _coconut_match_check_1:  #249 (line in Coconut source)

                return (None, [])  #249 (line in Coconut source)

        if not _coconut_match_check_1:  #250 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opts" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, BNode):  #250 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, BNode, 'BNode', 3)  #250 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #250 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_10[1]  #250 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_10[2]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_1 = True  #250 (line in Coconut source)
            if _coconut_match_check_1:  #250 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)
                l = _coconut_match_set_name_l  #250 (line in Coconut source)
                r = _coconut_match_set_name_r  #250 (line in Coconut source)

                left, reach_left = _binary(opts, l)  #251 (line in Coconut source)
                right, reach_right = _binary(opts, r)  #252 (line in Coconut source)
                half = opts.slHSep / 2  #253 (line in Coconut source)
                places = (  #254 (line in Coconut source)
                    [0, half]  #255 (line in Coconut source)
                    if left is None  #256 (line in Coconut source)
                    else [-half, 0]  #257 (line in Coconut source)
                    if right is None  #258 (line in Coconut source)
                    else _places(opts.slHSep, [reach_left, reach_right]))  #259 (line in Coconut source)
                return _coconut_tail_call_of(_above)(opts, x, places, [left, right], [reach_left, reach_right])  #261 (line in Coconut source)






        if _coconut_match_check_1 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _binary', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)




class FLTOpts(_coconut.NamedTuple("FLTOpts", [("forceLayoutOpts", 'ForceLayoutOpts'), ("edgeLen", 'float'), ("springK", 'float'), ("staticK", 'float')])):  #267 (line in Coconut source)
    """
    data ForceLayoutTreeOpts n = FLTOpts {_forceLayoutOpts :: ForceLayoutOpts n, _edgeLen :: n, _springK :: n, _staticK :: n}
    -- how long edges would like to be, how strongly they pull, and how
    --  strongly nodes that are next to each other push each other away
    """  #277 (line in Coconut source)

    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('forceLayoutOpts', 'edgeLen', 'springK', 'staticK')  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        forceLayoutOpts: ForceLayoutOpts  #267 (line in Coconut source)
        edgeLen: float  #267 (line in Coconut source)
        springK: float  #267 (line in Coconut source)
        staticK: float  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forceLayoutOpts, edgeLen, springK, staticK,) = _coconut.data_field_getters(4)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
    def __new__(cls,  #267 (line in Coconut source)
        forceLayoutOpts: ForceLayoutOpts=FLOpts(),  #268 (line in Coconut source)
        edgeLen: float=_math.sqrt(2),  #269 (line in Coconut source)
        springK: float=0.05,  #270 (line in Coconut source)
        staticK: float=0.1):  #271 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (forceLayoutOpts, edgeLen, springK, staticK))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #267 (line in Coconut source)
        _field_defaults = {"forceLayoutOpts": __new__.__defaults__[0], "edgeLen": __new__.__defaults__[1], "springK": __new__.__defaults__[2], "staticK": __new__.__defaults__[3]}  #267 (line in Coconut source)

    @staticmethod  #279 (line in Coconut source)
    def __def__() -> FLTOpts:  #280 (line in Coconut source)
        return FLTOpts()  #280 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forceLayoutOpts', 'edgeLen', 'springK', 'staticK'))  #280 (line in Coconut source)

if TYPE_CHECKING:  #283 (line in Coconut source)
    ForceLayoutTreeOpts = _coconut.TypeAliasType("ForceLayoutTreeOpts", 'FLTOpts')  # type: _coconut.typing.TypeAlias  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    ForceLayoutTreeOpts = _coconut_type_alias('ForceLayoutTreeOpts', 'FLTOpts', _coconut.globals())  #283 (line in Coconut source)


#: forceLayoutOpts :: Lens' (ForceLayoutTreeOpts n) (ForceLayoutOpts n)
forceLayoutOpts = _field("forceLayoutOpts")  #286 (line in Coconut source)

#: edgeLen, springK, staticK :: Lens' (ForceLayoutTreeOpts n) n
edgeLen = _field("edgeLen")  #289 (line in Coconut source)
springK = _field("springK")  #290 (line in Coconut source)
staticK = _field("staticK")  #291 (line in Coconut source)


def label(t: T.Any) -> T.Any:  #294 (line in Coconut source)
    """
    label :: Traversable t => t a -> t (a, PID)
    -- numbers everything in t from 0
    """  #298 (line in Coconut source)
    return mapAccumL(lambda i, x: (i + 1, (x, i)), 0, t)[1]  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def reconstruct(e: Ensemble, t: T.Any) -> T.Any:  #302 (line in Coconut source)
    """
    reconstruct :: Functor t => Ensemble V2 n -> t (a, PID) -> t (a, P2 n)
    -- looks up where the simulation has put everything
    """  #306 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, e.particles[i].pos if i in e.particles else origin)) for [x, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #308 (line in Coconut source)
    else:  #307 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #307 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #307 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #307 (line in Coconut source)
                x = _coconut.unmatched  #308 (line in Coconut source)
                i = _coconut.unmatched  #308 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #307 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, i))', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #307 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #307 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, i))', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #307 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_11[1]  #307 (line in Coconut source)
            if _coconut_match_kwargs:  #307 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, i))', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)
            x = _coconut_match_set_name_x  #307 (line in Coconut source)
            i = _coconut_match_set_name_i  #307 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #307 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, i))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)
            return (x, e.particles[i].pos if i in e.particles else origin)  #308 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(  #307 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((x, e.particles[i].pos if i in e.particles else origin)) for [x, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), t)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reconstruct)  #302 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #312 (line in Coconut source)

def treeToEnsemble(  #312 (line in Coconut source)
    opts: ForceLayoutTreeOpts,  #313 (line in Coconut source)
    t: Node[(_coconut.typing.Tuple[_coconut_typevar_A_7, Point])]) -> (  #314 (line in Coconut source)
    _coconut.typing.Tuple[Node[(_coconut.typing.Tuple[_coconut_typevar_A_7, PID])], Ensemble]):  #315 (line in Coconut source)
    """
    treeToEnsemble :: ForceLayoutTreeOpts n -> Tree (a, P2 n) -> (Tree (a, PID), Ensemble V2 n)
    -- where edges are springs, and neighbors on a level charged, but nothing moves up or down
    """  #319 (line in Coconut source)
    numbered = label(t)  #320 (line in Coconut source)
    rows = [[i for _, i in row] for row in levels(numbered)]  #321 (line in Coconut source)
    edges = foldTree(  #322 (line in Coconut source)
        lambda x, below: (  #323 (line in Coconut source)
            x[1], [  #324 (line in Coconut source)
                *((x[1], child) for child, _ in below),  #326 (line in Coconut source)
                *(edge for _, es in below for edge in es)]),  #327 (line in Coconut source)
        numbered  #330 (line in Coconut source)
        )[1]  #331 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, i)) for [_coconut_lambda_arg_0_0, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #333 (line in Coconut source)
    else:  #332 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #332 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #332 (line in Coconut source)
                x = _coconut.unmatched  #333 (line in Coconut source)
                i = _coconut.unmatched  #333 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, _), i))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #332 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, _), i))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #332 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_12[1]  #332 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, _), i))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #332 (line in Coconut source)
            if _coconut_match_kwargs:  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((x, _), i))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            x = _coconut_match_set_name_x  #332 (line in Coconut source)
            i = _coconut_match_set_name_i  #332 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #332 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((x, _), i))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
            return (x, i)  #333 (line in Coconut source)

    return (fmap((((lambda _coconut_lambda_arg_0: ([((x, i)) for [_coconut_lambda_arg_0_0, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), numbered),  #333 (line in Coconut source)
        Ensemble([  #334 (line in Coconut source)
                (edges, _coconut_partial(_sideways, _coconut_partial(hookeForce, opts.springK, opts.edgeLen))), (  #336 (line in Coconut source)
                    [(i, j) for row in rows for i, j in windowsof(2, row)],  #338 (line in Coconut source)
                    _coconut_partial(_sideways, _coconut_partial(coulombForce, opts.staticK)))],  #339 (line in Coconut source)
            frozendict({i: initParticle(p) for (_, p), i in numbered.__toList__()})))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeToEnsemble)  #312 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _sideways(force: T.Any, p: Point, q: Point) -> V2[float]:  #347 (line in Coconut source)
    return _coconut_tail_call_of(V2)(force(p, q).x, 0)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sideways)  #347 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def forceLayoutTree(t: Node[(_coconut.typing.Tuple[_coconut_typevar_A_8, Point])]) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_8, Point])]:  #350 (line in Coconut source)
    """
    forceLayoutTree :: Tree (a, P2 n) -> Tree (a, P2 n)
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(forceLayoutTree_)(FLTOpts(), t)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceLayoutTree)  #350 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def forceLayoutTree_(  #357 (line in Coconut source)
    opts: ForceLayoutTreeOpts,  #358 (line in Coconut source)
    t: Node[(_coconut.typing.Tuple[_coconut_typevar_A_9, Point])]  #359 (line in Coconut source)
    ) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_9, Point])]:  #360 (line in Coconut source)
    """
    forceLayoutTree' :: ForceLayoutTreeOpts n -> Tree (a, P2 n) -> Tree (a, P2 n)
    """  #363 (line in Coconut source)
    numbered, e = treeToEnsemble(opts, t)  #364 (line in Coconut source)
    return _coconut_tail_call_of(reconstruct)(forceLayout(opts.forceLayoutOpts, e), numbered)  #365 (line in Coconut source)


# a layout in circles around the root:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceLayoutTree_)  #357 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #375 (line in Coconut source)
def radialLayout(t: Node[_coconut_typevar_A_10]) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_10, Point])]:  #371 (line in Coconut source)
    """
    radialLayout :: Tree a -> Tree (a, P2 Double)
    -- every level has a circle, where each node gets an angle for its leaves
    """  #375 (line in Coconut source)
    counted: T.Any = foldTree(  #376 (line in Coconut source)
        lambda x, below: Node((x, sum((b.rootLabel[1] for b in below)) or 1), below), t)  #377 (line in Coconut source)
    # (each level's radius grows by half of this)
    weight = max((len(row) for row in levels(t))) / 2  #380 (line in Coconut source)

    def around(seed: T.Any) -> T.Any:  #382 (line in Coconut source)
        tree, depth, start, end = seed  #383 (line in Coconut source)
        x, leaves = tree.rootLabel  #384 (line in Coconut source)
        sizes = [b.rootLabel[1] for b in tree.subForest]  #385 (line in Coconut source)
        angles = [  #386 (line in Coconut source)
            start + (end - start) * n / leaves for n in scan((_coconut.operator.add), sizes, 0)]  #387 (line in Coconut source)
        r, middle = weight * depth / 2, start + end  #389 (line in Coconut source)
        return (  #390 (line in Coconut source)
            (x, P(V2(r * _math.cos(middle), r * _math.sin(middle)))), [  #391 (line in Coconut source)
                (b, depth + 1, *between)  #393 (line in Coconut source)
                for b, between in zip(tree.subForest, windowsof(2, angles))])  #394 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(around, None, lambda: {"T": lambda: T})  #382 (line in Coconut source)


    return _coconut_tail_call_of(unfoldTree)(around, (counted, 0, 0, _math.pi))  #398 (line in Coconut source)


# drawing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radialLayout)  #371 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #404 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def renderTree(  #404 (line in Coconut source)
    node: _coconut.typing.Callable[[_coconut_typevar_A_11], QDiagram],  #405 (line in Coconut source)
    edge: _coconut.typing.Callable[[Point, Point], QDiagram],  #406 (line in Coconut source)
    t: Node[(_coconut.typing.Tuple[_coconut_typevar_A_11, Point])]  #407 (line in Coconut source)
    ) -> QDiagram:  #408 (line in Coconut source)
    """
    renderTree
        :: (a -> QDiagram b V2 n m) -> (P2 n -> P2 n -> QDiagram b V2 n m)
        -> Tree (a, P2 n) -> QDiagram b V2 n m
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(renderTree_)(node, lambda x, y: edge(x[1], y[1]), t)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTree)  #404 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def renderTree_(  #417 (line in Coconut source)
    node: _coconut.typing.Callable[[_coconut_typevar_A_12], QDiagram],  #418 (line in Coconut source)
    edge: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_12, Point]), (_coconut.typing.Tuple[_coconut_typevar_A_12, Point])], QDiagram],  #419 (line in Coconut source)
    t: Node[(_coconut.typing.Tuple[_coconut_typevar_A_12, Point])]  #420 (line in Coconut source)
    ) -> QDiagram:  #421 (line in Coconut source)
    """
    renderTree'
        :: (a -> QDiagram b V2 n m) -> ((a, P2 n) -> (a, P2 n) -> QDiagram b V2 n m)
        -> Tree (a, P2 n) -> QDiagram b V2 n m
    -- where the edges are told what the nodes are, too
    """  #427 (line in Coconut source)

    def drawn(x: T.Any, below: T.Any) -> T.Any:  #429 (line in Coconut source)
        return (x,  #430 (line in Coconut source)
            mconcat([  #431 (line in Coconut source)
                moveTo(x[1], node(x[0])),  #432 (line in Coconut source)
                *(d for _, d in below),  #433 (line in Coconut source)
                *(edge(x, child) for child, _ in below)]))  #434 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"T": lambda: T})  #429 (line in Coconut source)


    return _coconut_tail_call_of(alignT)(centerX(foldTree(drawn, t)[1]))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTree_)  #417 (line in Coconut source)


__all__ = [  #441 (line in Coconut source)
    "BNode",  #442 (line in Coconut source)
    "BTree",  #443 (line in Coconut source)
    "edgeLen",  #444 (line in Coconut source)
    "Empty",  #445 (line in Coconut source)
    "FLTOpts",  #446 (line in Coconut source)
    "forceLayoutOpts",  #447 (line in Coconut source)
    "forceLayoutTree",  #448 (line in Coconut source)
    "forceLayoutTree_",  #449 (line in Coconut source)
    "ForceLayoutTreeOpts",  #450 (line in Coconut source)
    "label",  #451 (line in Coconut source)
    "leaf",  #452 (line in Coconut source)
    "radialLayout",  #453 (line in Coconut source)
    "reconstruct",  #454 (line in Coconut source)
    "renderTree",  #455 (line in Coconut source)
    "renderTree_",  #456 (line in Coconut source)
    "slHeight",  #457 (line in Coconut source)
    "slHSep",  #458 (line in Coconut source)
    "SLOpts",  #459 (line in Coconut source)
    "slVSep",  #460 (line in Coconut source)
    "slWidth",  #461 (line in Coconut source)
    "springK",  #462 (line in Coconut source)
    "staticK",  #463 (line in Coconut source)
    "symmLayout",  #464 (line in Coconut source)
    "symmLayout_",  #465 (line in Coconut source)
    "symmLayoutBin",  #466 (line in Coconut source)
    "symmLayoutBin_",  #467 (line in Coconut source)
    "SymmLayoutOpts",  #468 (line in Coconut source)
    "treeToEnsemble",  #469 (line in Coconut source)
    "uniqueXLayout"]  #470 (line in Coconut source)
