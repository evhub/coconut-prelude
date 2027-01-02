#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x33cc2367

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Numeric/Backprop/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Backprop.Internal: the variables, and going back through what was
computed from them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import heapq as _heapq  #6 (line in Coconut source)
import itertools as _itertools  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import _is_data  # NOQA (private)  #10 (line in Coconut source)
from prelude.base.classes import rebuild  # NOQA (private)  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #13 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #14 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #15 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #16 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #16 (line in Coconut source)
from prelude.Control.Lens.Traversal import partsOf  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #18 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #18 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #19 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #20 (line in Coconut source)
from prelude.Numeric.AD.Internal import ADNumber  #21 (line in Coconut source)
from prelude.Numeric.AD.Internal import new_level  #21 (line in Coconut source)
from prelude.Numeric.AD.Internal import Partials  #21 (line in Coconut source)
from prelude.Numeric.AD.Internal import value  #21 (line in Coconut source)
from prelude.Numeric.Backprop.Class import add  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Class import elements  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Class import zero  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Op import Op  #23 (line in Coconut source)
from prelude.Numeric.Backprop.Op import op1  #23 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opCoerce  #23 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opPartials  #23 (line in Coconut source)
from prelude.util import field_names  #24 (line in Coconut source)


# A computation is a graph of nodes, each of which knows those that it was computed from. The
# number of a node is higher than those of its inputs, so going from the highest to the lowest gets
# to a node only after everything that was computed from it.

_places: T.Iterator[int] = _itertools.count()  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


class _Node(_coconut.NamedTuple("_Node", [("place", 'int'), ("inputs", '_coconut.typing.Sequence[_Input]'), ("gradient", '_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]')])):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('place', 'inputs', 'gradient')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        place: int  #34 (line in Coconut source)
        inputs: _coconut.typing.Sequence[_Input]  #34 (line in Coconut source)
        gradient: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, inputs, gradient,) = _coconut.data_field_getters(3)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'inputs', 'gradient'))  #34 (line in Coconut source)


#: a node, and how to add to the gradient by it, which is _NOTHING at first
class _Input(_coconut.NamedTuple("_Input", [("node", '_Node'), ("plus", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')])):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('node', 'plus')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        node: _Node  #38 (line in Coconut source)
        plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node, plus,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node', 'plus'))  #38 (line in Coconut source)


_NOTHING: T.Any = object()  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


def _new_node(inputs: _coconut.typing.Sequence[_Input], gradient: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]) -> _Node:  #44 (line in Coconut source)
    return _Node(next(_places), inputs, gradient)  # NOQA (each node needs a number of its own)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_node)  #44 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _plus(so_far: T.Any, d: T.Any) -> T.Any:  #48 (line in Coconut source)
    if so_far is _NOTHING:  #48 (line in Coconut source)
        return d  #48 (line in Coconut source)
    return _coconut_tail_call_of(add)(so_far, d)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #48 (line in Coconut source)


def _gradients(node: _Node, d: T.Any) -> T.Dict[int, T.Any]:  #51 (line in Coconut source)
    """The gradients by the nodes that nothing comes before, by their numbers."""  #52 (line in Coconut source)
    found = {node.place: d}  #53 (line in Coconut source)
    waiting = [(-node.place, node),]  #54 (line in Coconut source)
    while waiting:  #55 (line in Coconut source)
        _go_back(found, waiting)  #56 (line in Coconut source)
    return found  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gradients)  #51 (line in Coconut source)


def _go_back(found: T.Dict[int, T.Any], waiting: T.List[(_coconut.typing.Tuple[int, _Node])]) -> None:  #60 (line in Coconut source)
    """Shares the gradient by the last node that's waiting between what it was computed from."""  #61 (line in Coconut source)
    _, node = _heapq.heappop(waiting)  #62 (line in Coconut source)
    if node.inputs:  #63 (line in Coconut source)
        gradients = node.gradient(found.pop(node.place))  #64 (line in Coconut source)
        consume(map(_coconut_partial(_give, found, waiting), node.inputs, gradients))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_back)  #60 (line in Coconut source)


def _give(  #68 (line in Coconut source)
    found: T.Dict[int, T.Any],  #69 (line in Coconut source)
    waiting: T.List[(_coconut.typing.Tuple[int, _Node])],  #70 (line in Coconut source)
    given: _Input,  #71 (line in Coconut source)
    d: T.Any  #72 (line in Coconut source)
    ) -> None:  #73 (line in Coconut source)
    place = given.node.place  #74 (line in Coconut source)
    if place not in found:  #75 (line in Coconut source)
        _heapq.heappush(waiting, (-place, given.node))  #76 (line in Coconut source)
    found[place] = given.plus(found.get(place, _NOTHING), d)  # NOQA (a table of what's known so far)  #77 (line in Coconut source)


# Variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give)  #68 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)
class BVar(ADNumber, _coconut.typing.Generic[_coconut_typevar_A_0]):  #83 (line in Coconut source)
    """
    data BVar s a
    -- a value of type a that knows what it was computed from. One of numbers is used like a number,
    -- and any other gives variables for its parts: v.name for a field, v[i] for an element,
    -- and all of them by going through it, or taking it apart with a, b = v
    """  #89 (line in Coconut source)
    holds_anything = True  #90 (line in Coconut source)

    def __init__(self, primal: _coconut_typevar_A_0, level: int=0, node: _coconut.typing.Optional[_Node]=None) -> None:  #92 (line in Coconut source)
        super().__init__(primal, level)  #93 (line in Coconut source)
        self.node = node  # NOQA (setting the fields of a new object)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def _lifted(  #96 (line in Coconut source)
        self,  #97 (line in Coconut source)
        name: str,  #98 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any],  #99 (line in Coconut source)
        partials: Partials,  #100 (line in Coconut source)
        args: T.Tuple[T.Any, ...]  #101 (line in Coconut source)
        ) -> T.Any:  #102 (line in Coconut source)
        if any(((_coconut.isinstance)(value(x), (list, str, bytes, dict)) for x in args)):  #103 (line in Coconut source)
            raise TypeError(f"{name} isn't a function of {[value(x) for x in args]!r}")  #104 (line in Coconut source)
        return _coconut_tail_call_of(liftOp)(opPartials(func, partials), args)  #105 (line in Coconut source)


    @_coconut_tco  #107 (line in Coconut source)
    def __getattr__(self, name: str) -> T.Any:  #107 (line in Coconut source)
        # (only called for what isn't an attribute of a BVar)
        if name.startswith("_") or name not in _names(value(self)):  #109 (line in Coconut source)
            raise AttributeError(f"{value(self)!r} has no field {name}")  #110 (line in Coconut source)
        return _coconut_tail_call_of(viewVar)(field(name), self)  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __getitem__(self, i: T.Any) -> BVar[T.Any]:  #113 (line in Coconut source)
        return _coconut_tail_call_of(liftOp1)(  #113 (line in Coconut source)
            op1(lambda x: (x[i], lambda d: _with_item(zero(x), i, d))), self)  #114 (line in Coconut source)


    def __iter__(self) -> T.Iterator[BVar[T.Any]]:  #117 (line in Coconut source)
        return iter(elements(splitBV(self)))  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __matmul__(self, other: T.Any) -> BVar[T.Any]:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_product_of)(self, other)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __rmatmul__(self, other: T.Any) -> BVar[T.Any]:  #121 (line in Coconut source)
        return _coconut_tail_call_of(_product_of)(other, self)  #121 (line in Coconut source)


    def __len__(self) -> int:  # type: ignore  #123 (line in Coconut source)
        return len(self.primal)  # type: ignore  #123 (line in Coconut source)

    # (since there's a __len__, but a variable of a number is as true as it is)

    def __bool__(self) -> bool:  #126 (line in Coconut source)
        return bool(value(self))  #126 (line in Coconut source)


    def __repr__(self) -> str:  #128 (line in Coconut source)
        return f"BVar({value(self)!r})"  #128 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #128 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def _product_of(x: T.Any, y: T.Any) -> BVar[T.Any]:  #131 (line in Coconut source)
    """x @ y, for prelude.Numeric.LinearAlgebra's vectors and matrices."""  #132 (line in Coconut source)
    from prelude.Numeric.LinearAlgebra.Backprop import product_of  #133 (line in Coconut source)
    return _coconut_tail_call_of(product_of)(x, y)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product_of)  #131 (line in Coconut source)


def _names(x: T.Any) -> T.List[str]:  #137 (line in Coconut source)
    return (list(field_names(type(x)))  #138 (line in Coconut source)
        if (_is_data)(x) or (hasattr)(x, "__dataclass_fields__") else [])  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #137 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _with_item(xs: T.Any, i: T.Any, x: T.Any) -> T.Any:  #144 (line in Coconut source)

        _coconut_case_xs_0 = xs  #146 (line in Coconut source)
        _coconut_case_i_0 = i  #146 (line in Coconut source)
        _coconut_case_x_0 = x  #146 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__bpWith__"):  #146 (line in Coconut source)
            return method(_coconut_case_xs_0, "__bpWith__")(_coconut_case_i_0, _coconut_case_x_0)  #146 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #147 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  # type: ignore  #147 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  # type: ignore  #147 (line in Coconut source)
            return type(_coconut_case_xs_1)({**_coconut_case_xs_1, i: x})  # type: ignore  #147 (line in Coconut source)
        _coconut_case_xs_2 = _coconut_sentinel  #148 (line in Coconut source)
        return rebuild(_coconut_case_xs_2, _replaced(list(_coconut_case_xs_2), i, x))  #148 (line in Coconut source)


else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('0 xs, i, x', {"xs": 'T.Any', "i": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #144 (line in Coconut source)
    def _with_item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #146 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #146 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_0  #146 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_1  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #146 (line in Coconut source)
                i = _coconut_match_set_name_i  #146 (line in Coconut source)
                x = _coconut_match_set_name_x  #146 (line in Coconut source)
                if (defines)(xs, "__bpWith__"):  #146 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__bpWith__"))(i, x)  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_0 = False  #146 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #147 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  # type: ignore  #147 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  # type: ignore  #147 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  # type: ignore  #147 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  # type: ignore  #147 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, T.Mapping):  # type: ignore  #147 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_3  # type: ignore  #147 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_4  # type: ignore  #147 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  # type: ignore  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #147 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #147 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #147 (line in Coconut source)
                xs = _coconut_match_set_name_xs  # type: ignore  #147 (line in Coconut source)
                i = _coconut_match_set_name_i  # type: ignore  #147 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #147 (line in Coconut source)

                return _coconut_tail_call_of(type(xs))({**xs, i: x})  # type: ignore  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #148 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #148 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_6  #148 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_7  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #148 (line in Coconut source)
                i = _coconut_match_set_name_i  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, _replaced(list(xs), i, x))  #148 (line in Coconut source)



        if _coconut_match_check_0 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_item', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




def _replaced(xs: T.List[T.Any], i: T.Any, x: T.Any) -> T.List[T.Any]:  #151 (line in Coconut source)
    _coconut_where_places_0 = range(len(xs))[i]  #153 (line in Coconut source)
    _coconut_where_new_0 = dict(zip(_coconut_where_places_0, x)) if (_coconut.isinstance)(_coconut_where_places_0, range) else {_coconut_where_places_0: x}  #154 (line in Coconut source)


    return [_coconut_where_new_0.get(k, old) for k, old in enumerate(xs)]  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #151 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #157 (line in Coconut source)

def constVar(x: _coconut_typevar_A_1) -> BVar[_coconut_typevar_A_1]:  #157 (line in Coconut source)
    """
    constVar :: a -> BVar s a
    -- a variable that isn't computed from anything, so nothing is recorded about it
    """  #161 (line in Coconut source)
    return BVar(x)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constVar)  #157 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def auto(x: _coconut_typevar_A_2) -> BVar[_coconut_typevar_A_2]:  #165 (line in Coconut source)
    """
    auto :: a -> BVar s a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(constVar)(x)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auto)  #165 (line in Coconut source)


def _is_of(level: int, v: T.Any) -> bool:  #172 (line in Coconut source)
    """Whether v is a variable of the call with a level, or a constant."""  #173 (line in Coconut source)
    return (_coconut.isinstance)(v, BVar) and v.level in (0, level)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_of)  #172 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #177 (line in Coconut source)

def liftOp(o: Op[_coconut_typevar_A_3], vs: _coconut.typing.Iterable[T.Any]) -> BVar[_coconut_typevar_A_3]:  #177 (line in Coconut source)
    """
    liftOp :: Reifies s W => Op as b -> Rec (BVar s) as -> BVar s b
    -- an Op as a function of variables. Anything else among them is a constant
    """  #181 (line in Coconut source)
    _coconut_where_args_0 = list(vs)  #186 (line in Coconut source)
    _coconut_where_level_0 = max((v.level for v in _coconut_where_args_0 if (_coconut.isinstance)(v, BVar)), default=0)  #187 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_gradient_0 = o.runOpWith([v.primal if _is_of(_coconut_where_level_0, v) else v for v in _coconut_where_args_0])  #188 (line in Coconut source)
    _coconut_where_given_0 = [i for i, v in enumerate(_coconut_where_args_0) if _is_of(_coconut_where_level_0, v) and v.level != 0]  #189 (line in Coconut source)


    return BVar(_coconut_where_y_0) if _coconut_where_level_0 == 0 else BVar(_coconut_where_y_0, _coconut_where_level_0, _new_node(  #182 (line in Coconut source)
        [_Input(_coconut_where_args_0[i].node, _plus) for i in _coconut_where_given_0],  #183 (line in Coconut source)
        lambda d: _chosen(_coconut_where_given_0, list(_coconut_where_gradient_0(d)))))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp)  #177 (line in Coconut source)


def _chosen(  #192 (line in Coconut source)
    places: T.List[int],  #193 (line in Coconut source)
    xs: T.List[T.Any]  #194 (line in Coconut source)
    ) -> T.List[T.Any]:  #195 (line in Coconut source)
    return [xs[i] for i in places]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #192 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def liftOp1(o: Op[_coconut_typevar_A_4], v: T.Any) -> BVar[_coconut_typevar_A_4]:  #198 (line in Coconut source)
    """
    liftOp1 :: Reifies s W => Op '[a] b -> BVar s a -> BVar s b
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(o, [v,])  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp1)  #198 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def liftOp2(o: Op[_coconut_typevar_A_5], v: T.Any, w: T.Any) -> BVar[_coconut_typevar_A_5]:  #205 (line in Coconut source)
    """
    liftOp2 :: Reifies s W => Op '[a, b] c -> BVar s a -> BVar s b -> BVar s c
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(o, [v, w])  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp2)  #205 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def liftOp3(o: Op[_coconut_typevar_A_6], v: T.Any, w: T.Any, u: T.Any) -> BVar[_coconut_typevar_A_6]:  #212 (line in Coconut source)
    """
    liftOp3 :: Reifies s W => Op '[a, b, c] d -> BVar s a -> BVar s b -> BVar s c -> BVar s d
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(o, [v, w, u])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp3)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _asVar(v: T.Any) -> BVar[T.Any]:  #219 (line in Coconut source)
    if (_coconut.isinstance)(v, BVar):  #219 (line in Coconut source)
        return v  #219 (line in Coconut source)
    return _coconut_tail_call_of(constVar)(v)  #219 (line in Coconut source)


# Parts of variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asVar)  #219 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def viewVar(l: Lens, v: T.Any) -> BVar[T.Any]:  #225 (line in Coconut source)
    """
    viewVar :: Reifies s W => Lens' b a -> BVar s b -> BVar s a
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(_viewed)(l, _asVar(v))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewVar)  #225 (line in Coconut source)


def _viewed(l: Lens, v: BVar[T.Any]) -> BVar[T.Any]:  #232 (line in Coconut source)
    # (the gradient is put into the one by the whole, which isn't made again for each part)
    _coconut_where_x_0 = view(l, v.primal)  #237 (line in Coconut source)


    return BVar(_coconut_where_x_0) if v.node is None else BVar(_coconut_where_x_0, v.level, _new_node(  #234 (line in Coconut source)
        [_Input(v.node, _coconut_partial(_plus_part, l, v.primal)),], lambda d: [d,]))  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_viewed)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _plus_part(l: Lens, whole: T.Any, so_far: T.Any, d: T.Any) -> T.Any:  #240 (line in Coconut source)
    if so_far is _NOTHING:  #241 (line in Coconut source)
        return _coconut_tail_call_of(set)(l, d, zero(whole))  #241 (line in Coconut source)
    return _coconut_tail_call_of(over)(l, _coconut_complex_partial(add, {1: d}, 2, ()), so_far)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus_part)  #240 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def setVar(l: Lens, w: T.Any, v: T.Any) -> BVar[T.Any]:  #244 (line in Coconut source)
    """
    setVar :: Reifies s W => Lens' b a -> BVar s a -> BVar s b -> BVar s b
    """  #247 (line in Coconut source)
    if TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((set(l, x, whole), lambda d: [view(l, d), set(l, zero(view(l, whole)), d)])) for  #249 (line in Coconut source)
            [x, whole] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #248 (line in Coconut source)
    else:  #248 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #248 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #248 (line in Coconut source)
                _coconut_match_set_name_whole = _coconut.unmatched  #248 (line in Coconut source)
                x = _coconut.unmatched  #248 (line in Coconut source)
                whole = _coconut.unmatched  #248 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #248 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([x, whole])', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #248 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #248 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([x, whole])', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #248 (line in Coconut source)
            _coconut_match_set_name_whole = _coconut_match_temp_9[1]  #248 (line in Coconut source)
            if _coconut_match_kwargs:  #248 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([x, whole])', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)
            x = _coconut_match_set_name_x  #248 (line in Coconut source)
            whole = _coconut_match_set_name_whole  #248 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #248 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([x, whole])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)
            return (set(l, x, whole), lambda d: [view(l, d), set(l, zero(view(l, whole)), d)])  #249 (line in Coconut source)

    return _coconut_tail_call_of(liftOp2)(Op(  #248 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((set(l, x, whole), lambda d: [view(l, d), set(l, zero(view(l, whole)), d)])) for  #249 (line in Coconut source)
        [x, whole] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #248 (line in Coconut source)
        , w, v)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setVar)  #244 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def overVar(l: Lens, func: _coconut.typing.Callable[[BVar[T.Any]], T.Any], v: T.Any) -> BVar[T.Any]:  #253 (line in Coconut source)
    """
    overVar :: Reifies s W => Lens' b a -> (BVar s a -> BVar s a) -> BVar s b -> BVar s b
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(setVar)(l, func(viewVar(l, v)), v)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overVar)  #253 (line in Coconut source)


def _parts(  #260 (line in Coconut source)
    v: BVar[T.Any],  #261 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #262 (line in Coconut source)
    joined: _coconut.typing.Callable[[T.List[T.Any]], T.Any]  #263 (line in Coconut source)
    ) -> T.List[BVar[T.Any]]:  #264 (line in Coconut source)
    """
    Variables for all of the parts of one, where joined makes the gradient by the whole from
    those by each part, which happens only once.
    """  #268 (line in Coconut source)
    _coconut_where_parts_0 = list(xs)  #273 (line in Coconut source)
    _coconut_where_whole_0 = _new_node(  #274 (line in Coconut source)
        [_Input(v.node, _plus),],  #275 (line in Coconut source)
        lambda found: [  #276 (line in Coconut source)
            joined(  #277 (line in Coconut source)
                [found[i] if i in found else zero(x) for i, x in enumerate(_coconut_where_parts_0)]),]  #278 (line in Coconut source)
        ) if v.node is not None else T.cast(T.Any, None)  #281 (line in Coconut source)


    return [BVar(x) for x in _coconut_where_parts_0] if v.node is None else [  #269 (line in Coconut source)
        BVar(x, v.level, _new_node([_Input(_coconut_where_whole_0, _coconut_partial(_plus_one_of, i)),], lambda d: [d,]))  #270 (line in Coconut source)
        for i, x in enumerate(_coconut_where_parts_0)]  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #260 (line in Coconut source)


def _plus_one_of(i: int, so_far: T.Any, d: T.Any) -> T.Any:  #284 (line in Coconut source)
    return {i: d} if so_far is _NOTHING else ident(so_far, side_effect=_coconut_complex_partial(_put, {1: i, 2: d}, 3, ()))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus_one_of)  #284 (line in Coconut source)


def _put(found: T.Dict[int, T.Any], i: int, d: T.Any) -> None:  #288 (line in Coconut source)
    found[i] = _plus(found.get(i, _NOTHING), d)  # NOQA (only _gradients has this)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #288 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def sequenceVar(v: T.Any) -> T.Any:  #292 (line in Coconut source)
    """
    sequenceVar :: (Traversable t, Reifies s W) => BVar s (t a) -> t (BVar s a)
    -- the variables of all of the elements of one
    """  #296 (line in Coconut source)
    _coconut_where_w_0 = _asVar(v)  #298 (line in Coconut source)
    _coconut_where_x_1 = splitBV(_coconut_where_w_0.primal)  #299 (line in Coconut source)


    return _coconut_tail_call_of(refilled)(_coconut_where_x_1, _parts(_coconut_where_w_0, elements(_coconut_where_x_1), _coconut_partial(refilled, _coconut_where_x_1)))  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceVar)  #292 (line in Coconut source)


def refilled(x: T.Any, ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #302 (line in Coconut source)
    """A Traversable with other elements."""  #303 (line in Coconut source)
    _coconut_where_new_1 = list(ys)  #305 (line in Coconut source)


    return mapAccumL(lambda i, _: (i + 1, _coconut_where_new_1[i]), 0, x)[1]  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(refilled)  #302 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def collectVar(vs: T.Any) -> BVar[T.Any]:  #308 (line in Coconut source)
    """
    collectVar :: (Foldable t, Functor t, Reifies s W) => t (BVar s a) -> BVar s (t a)
    -- the other way around from sequenceVar
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(Op(lambda xs: (refilled(vs, xs), lambda d: (  #313 (line in Coconut source)
        new for _, new in zip(xs, [*elements(d), *map(zero, xs[len(elements(d)):])]))))  #314 (line in Coconut source)
        , elements(vs))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collectVar)  #308 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def toListOfVar(t: Traversal, v: T.Any) -> T.List[BVar[T.Any]]:  #318 (line in Coconut source)
    """
    toListOfVar :: Reifies s W => Traversal' b a -> BVar s b -> [BVar s a]
    """  #321 (line in Coconut source)
    _coconut_where_w_1 = _asVar(v)  #323 (line in Coconut source)


    return _coconut_tail_call_of(_parts)(_coconut_where_w_1, toListOf(t, _coconut_where_w_1.primal), lambda ds: set(partsOf(t), ds, zero(_coconut_where_w_1.primal)))  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListOfVar)  #318 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def previewVar(t: Traversal, v: T.Any) -> Maybe[BVar[T.Any]]:  #326 (line in Coconut source)
    """
    previewVar :: Reifies s W => Traversal' b a -> BVar s b -> Maybe (BVar s a)
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(toListOfVar(t, v))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(previewVar)  #326 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def coerceVar(there: T.Any, back: T.Any, v: T.Any) -> BVar[T.Any]:  #333 (line in Coconut source)
    """
    coerceVar :: Coercible a b => BVar s a -> BVar s b
    -- there is the type to go to, and back the one that v is of
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(opCoerce(there, back), v)  #338 (line in Coconut source)


# Records of variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coerceVar)  #333 (line in Coconut source)


if TYPE_CHECKING:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def splitBV(v: T.Any) -> T.Any:  #344 (line in Coconut source)
        """
    splitBV :: … => BVar s (z f) -> z (BVar s)
    -- a data type, tuple, list, or mapping whose fields or elements are variables
    """  #344 (line in Coconut source)

        _coconut_case_v_0 = v  #350 (line in Coconut source)
        if not (_coconut.isinstance)(_coconut_case_v_0, BVar):  #350 (line in Coconut source)
            return _coconut_case_v_0  #350 (line in Coconut source)
        return _split(v, v.primal)  #351 (line in Coconut source)


else:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #344 (line in Coconut source)
    def splitBV(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #344 (line in Coconut source)
        """
    splitBV :: … => BVar s (z f) -> z (BVar s)
    -- a data type, tuple, list, or mapping whose fields or elements are variables
    """  #344 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #344 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #344 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #344 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #344 (line in Coconut source)
        if not _coconut_match_check_1:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #350 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_10  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_1 = True  #350 (line in Coconut source)
            if _coconut_match_check_1:  #350 (line in Coconut source)
                v = _coconut_match_set_name_v  #350 (line in Coconut source)
                if not (_coconut.isinstance)(v, BVar):  #350 (line in Coconut source)

                    return v  #350 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut_match_check_1 = False  #350 (line in Coconut source)

        if not _coconut_match_check_1:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #351 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_11  #351 (line in Coconut source)
                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                    _coconut_match_check_1 = True  #351 (line in Coconut source)
            if _coconut_match_check_1:  #351 (line in Coconut source)
                v = _coconut_match_set_name_v  #351 (line in Coconut source)

                return _coconut_tail_call_of(_split)(v, v.primal)  #351 (line in Coconut source)



        if _coconut_match_check_1 is False:  #344 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def splitBV', _coconut_match_args, _coconut_match_kwargs)  #344 (line in Coconut source)




if TYPE_CHECKING:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    def _split(v: BVar[T.Any], x: T.Any) -> T.Any:  #354 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #356 (line in Coconut source)
            _coconut_case_x_1 = x  #356 (line in Coconut source)
            return _split(v, splitBV(_coconut_case_x_1))  #356 (line in Coconut source)
        _coconut_case_item_0 = x  #357 (line in Coconut source)
        if _coconut.bool():  #357 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #357 (line in Coconut source)
            return makedata(  #357 (line in Coconut source)
                type(_coconut_case_x_2), *_parts(v, _coconut_case_x_2, lambda ds: makedata(type(_coconut_case_x_2), *ds)))  #358 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #360 (line in Coconut source)
        return refilled(_coconut_case_x_3, _parts(v, elements(_coconut_case_x_3), _coconut_partial(refilled, _coconut_case_x_3)))  #360 (line in Coconut source)


else:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    @_coconut_match_params('0 v, x', {"v": 'BVar[T.Any]', "x": 'T.Any', "return": 'T.Any'})  #354 (line in Coconut source)
    def _split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)

        while True:  #354 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #354 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #354 (line in Coconut source)
            if not _coconut_match_check_2:  #356 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #356 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #356 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_12  #356 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_13, BVar):  #356 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_2 = True  #356 (line in Coconut source)
                if _coconut_match_check_2:  #356 (line in Coconut source)
                    v = _coconut_match_set_name_v  #356 (line in Coconut source)
                    x = _coconut_match_set_name_x  #356 (line in Coconut source)

                    try:  #356 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #356 (line in Coconut source)
                    except _coconut.NameError:  #356 (line in Coconut source)
                        _coconut_tre_check_0 = False  #356 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #356 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (v, splitBV(x),), {}  #356 (line in Coconut source)
                        continue  #356 (line in Coconut source)
                    else:  #356 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(v, splitBV(x))  #356 (line in Coconut source)


            if not _coconut_match_check_2:  #357 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #357 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #357 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #357 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_14  #357 (line in Coconut source)
                    if (_is_data)(_coconut_match_temp_15):  #357 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_2 = True  #357 (line in Coconut source)
                if _coconut_match_check_2:  #357 (line in Coconut source)
                    v = _coconut_match_set_name_v  #357 (line in Coconut source)
                    x = _coconut_match_set_name_x  #357 (line in Coconut source)

                    return makedata(  #357 (line in Coconut source)
                        type(x), *_parts(v, x, lambda ds: makedata(type(x), *ds)))  #358 (line in Coconut source)

            if not _coconut_match_check_2:  #360 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #360 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #360 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_16  #360 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #360 (line in Coconut source)
                    if not _coconut_match_kwargs:  #360 (line in Coconut source)
                        _coconut_match_check_2 = True  #360 (line in Coconut source)
                if _coconut_match_check_2:  #360 (line in Coconut source)
                    v = _coconut_match_set_name_v  #360 (line in Coconut source)
                    x = _coconut_match_set_name_x  #360 (line in Coconut source)

                    return _coconut_tail_call_of(refilled)(x, _parts(v, elements(x), _coconut_partial(refilled, x)))  #360 (line in Coconut source)



            if _coconut_match_check_2 is False:  #354 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _split', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
            return None  #354 (line in Coconut source)

    _coconut_recursive_func_0 = _split  #354 (line in Coconut source)



@_coconut_tco  #363 (line in Coconut source)
def joinBV(z: T.Any) -> BVar[T.Any]:  #363 (line in Coconut source)
    """
    joinBV :: … => z (BVar s) -> BVar s (z f)
    -- the variable of a whole whose parts are variables, however deep they are in it
    """  #367 (line in Coconut source)
    if (_coconut.isinstance)(z, BVar):  #368 (line in Coconut source)
        return z  #368 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(Op(lambda xs: (_joined(iter(xs), z), lambda d: _at_variables(z, d))), _variables(z))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinBV)  #363 (line in Coconut source)


if TYPE_CHECKING:  #373 (line in Coconut source)
    def _variables(z: T.Any) -> T.List[T.Any]:  #373 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #375 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_2):  #375 (line in Coconut source)
            _coconut_case_z_0 = z  #375 (line in Coconut source)
            return [_coconut_case_z_0,]  #375 (line in Coconut source)
        return [v for part in _children(z) for v in _variables(part)]  #376 (line in Coconut source)


else:  #373 (line in Coconut source)
    @_coconut_match_params('0 z', {"z": 'T.Any', "return": 'T.List[T.Any]'})  #373 (line in Coconut source)
    def _variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #373 (line in Coconut source)
        if not _coconut_match_check_3:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #375 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_18, BVar):  #375 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_18  #375 (line in Coconut source)
                    if not _coconut_match_kwargs:  #375 (line in Coconut source)
                        _coconut_match_check_3 = True  #375 (line in Coconut source)
            if _coconut_match_check_3:  #375 (line in Coconut source)
                z = _coconut_match_set_name_z  #375 (line in Coconut source)

                return [z,]  #375 (line in Coconut source)

        if not _coconut_match_check_3:  #376 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #376 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #376 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_19  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_3 = True  #376 (line in Coconut source)
            if _coconut_match_check_3:  #376 (line in Coconut source)
                z = _coconut_match_set_name_z  #376 (line in Coconut source)

                return [v for part in _children(z) for v in _variables(part)]  #376 (line in Coconut source)



        if _coconut_match_check_3 is False:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variables', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)




if TYPE_CHECKING:  #379 (line in Coconut source)
    def _at_variables(z: T.Any, d: T.Any) -> T.List[T.Any]:  #379 (line in Coconut source)
        """The parts of d where there are variables in z."""  #379 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #382 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_3):  #382 (line in Coconut source)
            _coconut_case_z_1 = z  #382 (line in Coconut source)
            return [d,]  #382 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #383 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_4):  #384 (line in Coconut source)
            _coconut_case_z_2 = z  #384 (line in Coconut source)
            return [x for key, part in _coconut_case_z_2.items() for x in _at_variables(part, d[key])]  #384 (line in Coconut source)
        return [  #386 (line in Coconut source)
            x  #387 (line in Coconut source)
            for part, of_it in zip(_children(z), _children(d))  #388 (line in Coconut source)
            for x in _at_variables(part, of_it)]  #389 (line in Coconut source)


else:  #379 (line in Coconut source)
    @_coconut_match_params('0 z, d', {"z": 'T.Any', "d": 'T.Any', "return": 'T.List[T.Any]'})  #379 (line in Coconut source)
    def _at_variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """The parts of d where there are variables in z."""  #379 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #379 (line in Coconut source)
        if not _coconut_match_check_4:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #382 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #382 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_20, BVar):  #382 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_20  #382 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_21  #382 (line in Coconut source)
                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                        _coconut_match_check_4 = True  #382 (line in Coconut source)
            if _coconut_match_check_4:  #382 (line in Coconut source)
                z = _coconut_match_set_name_z  #382 (line in Coconut source)
                d = _coconut_match_set_name_d  #382 (line in Coconut source)

                return [d,]  #382 (line in Coconut source)

        if not _coconut_match_check_4:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #383 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #383 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, T.Mapping):  #383 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_22  #383 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_23  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_4 = True  #383 (line in Coconut source)
            if _coconut_match_check_4:  #383 (line in Coconut source)
                z = _coconut_match_set_name_z  #383 (line in Coconut source)
                d = _coconut_match_set_name_d  #383 (line in Coconut source)

                return [x for key, part in z.items() for x in _at_variables(part, d[key])]  #384 (line in Coconut source)

        if not _coconut_match_check_4:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #386 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #386 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_24  #386 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_25  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_4 = True  #386 (line in Coconut source)
            if _coconut_match_check_4:  #386 (line in Coconut source)
                z = _coconut_match_set_name_z  #386 (line in Coconut source)
                d = _coconut_match_set_name_d  #386 (line in Coconut source)

                return [x  #387 (line in Coconut source)
                    for part, of_it in zip(_children(z), _children(d))  #388 (line in Coconut source)
                    for x in _at_variables(part, of_it)]  #389 (line in Coconut source)



        if _coconut_match_check_4 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _at_variables', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)




if TYPE_CHECKING:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def _joined(xs: T.Any, z: T.Any) -> T.Any:  #393 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #395 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_5):  #395 (line in Coconut source)
            _coconut_case_z_3 = z  #395 (line in Coconut source)
            return next(xs)  #395 (line in Coconut source)
        _coconut_case_z_4 = z  #396 (line in Coconut source)
        if not _variables(_coconut_case_z_4):  #396 (line in Coconut source)
            return _coconut_case_z_4  #396 (line in Coconut source)
        _coconut_case_item_1 = z  #397 (line in Coconut source)
        if _coconut.bool():  #397 (line in Coconut source)
            _coconut_case_z_5 = _coconut_sentinel  #397 (line in Coconut source)
            return makedata(type(_coconut_case_z_5), *[_joined(xs, part) for part in _coconut_case_z_5])  #397 (line in Coconut source)
        _coconut_case_z_6 = _coconut_sentinel  #398 (line in Coconut source)
        return refilled(_coconut_case_z_6, [_joined(xs, part) for part in _children(_coconut_case_z_6)])  #398 (line in Coconut source)


else:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('0 xs, z', {"xs": 'T.Any', "z": 'T.Any', "return": 'T.Any'})  #393 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #393 (line in Coconut source)
        if not _coconut_match_check_5:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #395 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #395 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_26  #395 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_27, BVar):  #395 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_27  #395 (line in Coconut source)
                    if not _coconut_match_kwargs:  #395 (line in Coconut source)
                        _coconut_match_check_5 = True  #395 (line in Coconut source)
            if _coconut_match_check_5:  #395 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #395 (line in Coconut source)
                z = _coconut_match_set_name_z  #395 (line in Coconut source)

                return next(xs)  #395 (line in Coconut source)

        if not _coconut_match_check_5:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #396 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_28  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_5 = True  #396 (line in Coconut source)
            if _coconut_match_check_5:  #396 (line in Coconut source)
                z = _coconut_match_set_name_z  #396 (line in Coconut source)
                if not _variables(z):  #396 (line in Coconut source)

                    return z  #396 (line in Coconut source)
                else:  #396 (line in Coconut source)
                    _coconut_match_check_5 = False  #396 (line in Coconut source)

        if not _coconut_match_check_5:  #397 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #397 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #397 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #397 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_29  #397 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_30):  #397 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_30  #397 (line in Coconut source)
                    if not _coconut_match_kwargs:  #397 (line in Coconut source)
                        _coconut_match_check_5 = True  #397 (line in Coconut source)
            if _coconut_match_check_5:  #397 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #397 (line in Coconut source)
                z = _coconut_match_set_name_z  #397 (line in Coconut source)

                return makedata(type(z), *[_joined(xs, part) for part in z])  #397 (line in Coconut source)

        if not _coconut_match_check_5:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #398 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #398 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_31  #398 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_32  #398 (line in Coconut source)
                if not _coconut_match_kwargs:  #398 (line in Coconut source)
                    _coconut_match_check_5 = True  #398 (line in Coconut source)
            if _coconut_match_check_5:  #398 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #398 (line in Coconut source)
                z = _coconut_match_set_name_z  #398 (line in Coconut source)

                return _coconut_tail_call_of(refilled)(z, [_joined(xs, part) for part in _children(z)])  #398 (line in Coconut source)



        if _coconut_match_check_5 is False:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)




if TYPE_CHECKING:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    def _children(z: T.Any) -> T.List[T.Any]:  #401 (line in Coconut source)

        _coconut_case_item_2 = z  #403 (line in Coconut source)
        if _coconut.bool():  #403 (line in Coconut source)
            _coconut_case_z_7 = _coconut_sentinel  #403 (line in Coconut source)
            return []  #403 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #404 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_6):  #404 (line in Coconut source)
            _coconut_case_z_8 = _coconut_sentinel  #404 (line in Coconut source)
            return list(_coconut_case_z_8.values())  #404 (line in Coconut source)
        _coconut_case_item_3 = z  #405 (line in Coconut source)
        if _coconut.bool():  #405 (line in Coconut source)
            _coconut_case_z_9 = _coconut_sentinel  #405 (line in Coconut source)
            return list(_coconut_case_z_9)  #405 (line in Coconut source)
        _coconut_case_z_10 = _coconut_sentinel  #406 (line in Coconut source)
        if (hasattr)(_coconut_case_z_10, "__iter__"):  #406 (line in Coconut source)
            return elements(_coconut_case_z_10)  #406 (line in Coconut source)
        return []  #407 (line in Coconut source)


# Running it all:


else:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    @_coconut_match_params('0 z', {"z": 'T.Any', "return": 'T.List[T.Any]'})  #401 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #401 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #401 (line in Coconut source)
        if not _coconut_match_check_6:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #403 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_33, (str, bytes)):  #403 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_33  #403 (line in Coconut source)
                    if not _coconut_match_kwargs:  #403 (line in Coconut source)
                        _coconut_match_check_6 = True  #403 (line in Coconut source)
            if _coconut_match_check_6:  #403 (line in Coconut source)
                z = _coconut_match_set_name_z  #403 (line in Coconut source)

                return []  #403 (line in Coconut source)

        if not _coconut_match_check_6:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #404 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, T.Mapping):  #404 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_34  #404 (line in Coconut source)
                    if not _coconut_match_kwargs:  #404 (line in Coconut source)
                        _coconut_match_check_6 = True  #404 (line in Coconut source)
            if _coconut_match_check_6:  #404 (line in Coconut source)
                z = _coconut_match_set_name_z  #404 (line in Coconut source)

                return list(z.values())  #404 (line in Coconut source)

        if not _coconut_match_check_6:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #405 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_35):  #405 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_35  #405 (line in Coconut source)
                    if not _coconut_match_kwargs:  #405 (line in Coconut source)
                        _coconut_match_check_6 = True  #405 (line in Coconut source)
            if _coconut_match_check_6:  #405 (line in Coconut source)
                z = _coconut_match_set_name_z  #405 (line in Coconut source)

                return list(z)  #405 (line in Coconut source)

        if not _coconut_match_check_6:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #406 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_36  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_6 = True  #406 (line in Coconut source)
            if _coconut_match_check_6:  #406 (line in Coconut source)
                z = _coconut_match_set_name_z  #406 (line in Coconut source)
                if (hasattr)(z, "__iter__"):  #406 (line in Coconut source)

                    return _coconut_tail_call_of(elements)(z)  #406 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    _coconut_match_check_6 = False  #406 (line in Coconut source)

        if not _coconut_match_check_6:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 1:  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_6 = True  #407 (line in Coconut source)
            if _coconut_match_check_6:  #407 (line in Coconut source)

                return []  #407 (line in Coconut source)






        if _coconut_match_check_6 is False:  #401 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs)  #401 (line in Coconut source)




def backpropWithN(  #413 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[BVar[T.Any]]], T.Any],  #414 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]) -> (  #415 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.List[T.Any]])]):  #416 (line in Coconut source)
    """
    backpropWithN ::
        (forall s. Reifies s W => Rec (BVar s) as -> BVar s b) -> Rec Identity as
            -> (b, b -> Rec Identity as)
    -- the result, and a function from the gradient by it to the gradients by the arguments
    """  #422 (line in Coconut source)
    _coconut_where_level_1 = new_level()  #424 (line in Coconut source)
    _coconut_where_inputs_0 = [BVar(x, _coconut_where_level_1, _new_node([], const([]))) for x in xs]  #425 (line in Coconut source)
    _coconut_where_v_0 = joinBV(func(_coconut_where_inputs_0))  #426 (line in Coconut source)


    return (_result(_coconut_where_level_1, _coconut_where_v_0), _coconut_partial(_by_inputs, _coconut_where_inputs_0, _coconut_where_v_0))  #423 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpropWithN)  #413 (line in Coconut source)


def _result(level: int, v: BVar[T.Any]) -> T.Any:  #429 (line in Coconut source)
    return v.primal if _is_of(level, v) else v  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #429 (line in Coconut source)


def _by_inputs(inputs: T.List[BVar[T.Any]], v: BVar[T.Any], d: T.Any) -> T.List[T.Any]:  #432 (line in Coconut source)
    _coconut_where_found_0 = (  #438 (line in Coconut source)
        _gradients(v.node, d)  #439 (line in Coconut source)
        if v.node is not None and v.level == inputs[0].level  #440 (line in Coconut source)
        else {})  #441 (line in Coconut source)


    return [  #433 (line in Coconut source)
        _coconut_where_found_0[place] if place in _coconut_where_found_0 else zero(x.primal)  #434 (line in Coconut source)
        for x in inputs  #435 (line in Coconut source)
        for place in (T.cast(_Node, x.node).place,)]  #436 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_inputs)  #432 (line in Coconut source)


__all__ = [  #445 (line in Coconut source)
    "BVar",  #446 (line in Coconut source)
    "constVar",  #447 (line in Coconut source)
    "auto",  #448 (line in Coconut source)
    "liftOp",  #449 (line in Coconut source)
    "liftOp1",  #450 (line in Coconut source)
    "liftOp2",  #451 (line in Coconut source)
    "liftOp3",  #452 (line in Coconut source)
    "viewVar",  #453 (line in Coconut source)
    "setVar",  #454 (line in Coconut source)
    "overVar",  #455 (line in Coconut source)
    "sequenceVar",  #456 (line in Coconut source)
    "refilled",  #457 (line in Coconut source)
    "collectVar",  #458 (line in Coconut source)
    "toListOfVar",  #459 (line in Coconut source)
    "previewVar",  #460 (line in Coconut source)
    "coerceVar",  #461 (line in Coconut source)
    "splitBV",  #462 (line in Coconut source)
    "joinBV",  #463 (line in Coconut source)
    "backpropWithN"]  #464 (line in Coconut source)
