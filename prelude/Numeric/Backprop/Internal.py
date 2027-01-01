#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ad3fac5

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #12 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #13 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #14 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #15 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #15 (line in Coconut source)
from prelude.Control.Lens.Traversal import partsOf  #16 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #17 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #18 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #19 (line in Coconut source)
from prelude.Numeric.AD.Internal import ADNumber  #20 (line in Coconut source)
from prelude.Numeric.AD.Internal import new_level  #20 (line in Coconut source)
from prelude.Numeric.AD.Internal import Partials  #20 (line in Coconut source)
from prelude.Numeric.AD.Internal import value  #20 (line in Coconut source)
from prelude.Numeric.Backprop.Class import add  #21 (line in Coconut source)
from prelude.Numeric.Backprop.Class import elements  #21 (line in Coconut source)
from prelude.Numeric.Backprop.Class import zero  #21 (line in Coconut source)
from prelude.Numeric.Backprop.Op import Op  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Op import op1  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opCoerce  #22 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opPartials  #22 (line in Coconut source)
from prelude.util import field_names  #23 (line in Coconut source)


# A computation is a graph of nodes, each of which knows those that it was computed from. The
# number of a node is higher than those of its inputs, so going from the highest to the lowest gets
# to a node only after everything that was computed from it.

_places: T.Iterator[int] = _itertools.count()  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


class _Node(_coconut.NamedTuple("_Node", [("place", 'int'), ("inputs", '_coconut.typing.Sequence[_Input]'), ("gradient", '_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]')])):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('place', 'inputs', 'gradient')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        place: int  #33 (line in Coconut source)
        inputs: _coconut.typing.Sequence[_Input]  #33 (line in Coconut source)
        gradient: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, inputs, gradient,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'inputs', 'gradient'))  #33 (line in Coconut source)


#: a node, and how to add to the gradient by it, which is _NOTHING at first
class _Input(_coconut.NamedTuple("_Input", [("node", '_Node'), ("plus", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')])):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('node', 'plus')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        node: _Node  #37 (line in Coconut source)
        plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node, plus,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node', 'plus'))  #37 (line in Coconut source)


_NOTHING: T.Any = object()  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


def _new_node(inputs: _coconut.typing.Sequence[_Input], gradient: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]) -> _Node:  #43 (line in Coconut source)
    return _Node(next(_places), inputs, gradient)  # NOQA (each node needs a number of its own)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_node)  #43 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _plus(so_far: T.Any, d: T.Any) -> T.Any:  #47 (line in Coconut source)
    if so_far is _NOTHING:  #47 (line in Coconut source)
        return d  #47 (line in Coconut source)
    return _coconut_tail_call_of(add)(so_far, d)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #47 (line in Coconut source)


def _gradients(node: _Node, d: T.Any) -> T.Dict[int, T.Any]:  #50 (line in Coconut source)
    """The gradients by the nodes that nothing comes before, by their numbers."""  #51 (line in Coconut source)
    found = {node.place: d}  #52 (line in Coconut source)
    waiting = [(-node.place, node),]  #53 (line in Coconut source)
    while waiting:  #54 (line in Coconut source)
        _go_back(found, waiting)  #55 (line in Coconut source)
    return found  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gradients)  #50 (line in Coconut source)


def _go_back(found: T.Dict[int, T.Any], waiting: T.List[(_coconut.typing.Tuple[int, _Node])]) -> None:  #59 (line in Coconut source)
    """Shares the gradient by the last node that's waiting between what it was computed from."""  #60 (line in Coconut source)
    _, node = _heapq.heappop(waiting)  #61 (line in Coconut source)
    if node.inputs:  #62 (line in Coconut source)
        gradients = node.gradient(found.pop(node.place))  #63 (line in Coconut source)
        consume(map(_coconut_partial(_give, found, waiting), node.inputs, gradients))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_back)  #59 (line in Coconut source)


def _give(  #67 (line in Coconut source)
    found: T.Dict[int, T.Any],  #68 (line in Coconut source)
    waiting: T.List[(_coconut.typing.Tuple[int, _Node])],  #69 (line in Coconut source)
    given: _Input,  #70 (line in Coconut source)
    d: T.Any  #71 (line in Coconut source)
    ) -> None:  #72 (line in Coconut source)
    place = given.node.place  #73 (line in Coconut source)
    if place not in found:  #74 (line in Coconut source)
        _heapq.heappush(waiting, (-place, given.node))  #75 (line in Coconut source)
    found[place] = given.plus(found.get(place, _NOTHING), d)  # NOQA (a table of what's known so far)  #76 (line in Coconut source)


# Variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)
class BVar(ADNumber, _coconut.typing.Generic[_coconut_typevar_A_0]):  #82 (line in Coconut source)
    """
    data BVar s a
    -- a value of type a that knows what it was computed from. One of numbers is used like a number,
    -- and any other gives variables for its parts: v.name for a field, v[i] for an element,
    -- and all of them by going through it, or taking it apart with a, b = v
    """  #88 (line in Coconut source)
    holds_anything = True  #89 (line in Coconut source)

    def __init__(self, primal: _coconut_typevar_A_0, level: int=0, node: _coconut.typing.Optional[_Node]=None) -> None:  #91 (line in Coconut source)
        super().__init__(primal, level)  #92 (line in Coconut source)
        self.node = node  # NOQA (setting the fields of a new object)  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def _lifted(  #95 (line in Coconut source)
        self,  #96 (line in Coconut source)
        name: str,  #97 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any],  #98 (line in Coconut source)
        partials: Partials,  #99 (line in Coconut source)
        args: T.Tuple[T.Any, ...]  #100 (line in Coconut source)
        ) -> T.Any:  #101 (line in Coconut source)
        if any(((_coconut.isinstance)(value(x), (list, str, bytes, dict)) for x in args)):  #102 (line in Coconut source)
            raise TypeError(f"{name} isn't a function of {[value(x) for x in args]!r}")  #103 (line in Coconut source)
        return _coconut_tail_call_of(liftOp)(opPartials(func, partials), args)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __getattr__(self, name: str) -> T.Any:  #106 (line in Coconut source)
        # (only called for what isn't an attribute of a BVar)
        if name.startswith("_") or name not in _names(value(self)):  #108 (line in Coconut source)
            raise AttributeError(f"{value(self)!r} has no field {name}")  #109 (line in Coconut source)
        return _coconut_tail_call_of(viewVar)(field(name), self)  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def __getitem__(self, i: T.Any) -> BVar[T.Any]:  #112 (line in Coconut source)
        return _coconut_tail_call_of(liftOp1)(  #112 (line in Coconut source)
            op1(lambda x: (x[i], lambda d: _with_item(zero(x), i, d))), self)  #113 (line in Coconut source)


    def __iter__(self) -> T.Iterator[BVar[T.Any]]:  #116 (line in Coconut source)
        return iter(elements(splitBV(self)))  #116 (line in Coconut source)


    def __len__(self) -> int:  # type: ignore  #118 (line in Coconut source)
        return len(self.primal)  # type: ignore  #118 (line in Coconut source)

    # (since there's a __len__, but a variable of a number is as true as it is)

    def __bool__(self) -> bool:  #121 (line in Coconut source)
        return bool(value(self))  #121 (line in Coconut source)


    def __repr__(self) -> str:  #123 (line in Coconut source)
        return f"BVar({value(self)!r})"  #123 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #123 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

def _names(x: T.Any) -> T.List[str]:  #126 (line in Coconut source)
    return (list(field_names(type(x)))  #127 (line in Coconut source)
        if (_is_data)(x) or (hasattr)(x, "__dataclass_fields__") else [])  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #126 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _with_item(xs: T.Any, i: T.Any, x: T.Any) -> T.Any:  #133 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #135 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  # type: ignore  #135 (line in Coconut source)
            _coconut_case_xs_0 = xs  # type: ignore  #135 (line in Coconut source)
            return type(_coconut_case_xs_0)({**_coconut_case_xs_0, i: x})  # type: ignore  #135 (line in Coconut source)
        return rebuild(xs, _replaced(list(xs), i, x))  #136 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('0 xs, i, x', {"xs": 'T.Any', "i": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #133 (line in Coconut source)
    def _with_item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #135 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  # type: ignore  #135 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  # type: ignore  #135 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  # type: ignore  #135 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  # type: ignore  #135 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, T.Mapping):  # type: ignore  #135 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  # type: ignore  #135 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_1  # type: ignore  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  # type: ignore  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #135 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #135 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #135 (line in Coconut source)
                xs = _coconut_match_set_name_xs  # type: ignore  #135 (line in Coconut source)
                i = _coconut_match_set_name_i  # type: ignore  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #135 (line in Coconut source)

                return _coconut_tail_call_of(type(xs))({**xs, i: x})  # type: ignore  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #136 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #136 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #136 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #136 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_4  #136 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #136 (line in Coconut source)
                i = _coconut_match_set_name_i  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, _replaced(list(xs), i, x))  #136 (line in Coconut source)



        if _coconut_match_check_0 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_item', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)




def _replaced(xs: T.List[T.Any], i: T.Any, x: T.Any) -> T.List[T.Any]:  #139 (line in Coconut source)
    _coconut_where_places_0 = range(len(xs))[i]  #141 (line in Coconut source)
    _coconut_where_new_0 = dict(zip(_coconut_where_places_0, x)) if (_coconut.isinstance)(_coconut_where_places_0, range) else {_coconut_where_places_0: x}  #142 (line in Coconut source)


    return [_coconut_where_new_0.get(k, old) for k, old in enumerate(xs)]  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #139 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #145 (line in Coconut source)

def constVar(x: _coconut_typevar_A_1) -> BVar[_coconut_typevar_A_1]:  #145 (line in Coconut source)
    """
    constVar :: a -> BVar s a
    -- a variable that isn't computed from anything, so nothing is recorded about it
    """  #149 (line in Coconut source)
    return BVar(x)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constVar)  #145 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def auto(x: _coconut_typevar_A_2) -> BVar[_coconut_typevar_A_2]:  #153 (line in Coconut source)
    """
    auto :: a -> BVar s a
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(constVar)(x)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auto)  #153 (line in Coconut source)


def _is_of(level: int, v: T.Any) -> bool:  #160 (line in Coconut source)
    """Whether v is a variable of the call with a level, or a constant."""  #161 (line in Coconut source)
    return (_coconut.isinstance)(v, BVar) and v.level in (0, level)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_of)  #160 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #165 (line in Coconut source)

def liftOp(o: Op[_coconut_typevar_A_3], vs: _coconut.typing.Iterable[T.Any]) -> BVar[_coconut_typevar_A_3]:  #165 (line in Coconut source)
    """
    liftOp :: Reifies s W => Op as b -> Rec (BVar s) as -> BVar s b
    -- an Op as a function of variables. Anything else among them is a constant
    """  #169 (line in Coconut source)
    _coconut_where_args_0 = list(vs)  #174 (line in Coconut source)
    _coconut_where_level_0 = max((v.level for v in _coconut_where_args_0 if (_coconut.isinstance)(v, BVar)), default=0)  #175 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_gradient_0 = o.runOpWith([v.primal if _is_of(_coconut_where_level_0, v) else v for v in _coconut_where_args_0])  #176 (line in Coconut source)
    _coconut_where_given_0 = [i for i, v in enumerate(_coconut_where_args_0) if _is_of(_coconut_where_level_0, v) and v.level != 0]  #177 (line in Coconut source)


    return BVar(_coconut_where_y_0) if _coconut_where_level_0 == 0 else BVar(_coconut_where_y_0, _coconut_where_level_0, _new_node(  #170 (line in Coconut source)
        [_Input(_coconut_where_args_0[i].node, _plus) for i in _coconut_where_given_0],  #171 (line in Coconut source)
        lambda d: _chosen(_coconut_where_given_0, list(_coconut_where_gradient_0(d)))))  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp)  #165 (line in Coconut source)


def _chosen(  #180 (line in Coconut source)
    places: T.List[int],  #181 (line in Coconut source)
    xs: T.List[T.Any]  #182 (line in Coconut source)
    ) -> T.List[T.Any]:  #183 (line in Coconut source)
    return [xs[i] for i in places]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #180 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def liftOp1(o: Op[_coconut_typevar_A_4], v: T.Any) -> BVar[_coconut_typevar_A_4]:  #186 (line in Coconut source)
    """
    liftOp1 :: Reifies s W => Op '[a] b -> BVar s a -> BVar s b
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(o, [v,])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp1)  #186 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def liftOp2(o: Op[_coconut_typevar_A_5], v: T.Any, w: T.Any) -> BVar[_coconut_typevar_A_5]:  #193 (line in Coconut source)
    """
    liftOp2 :: Reifies s W => Op '[a, b] c -> BVar s a -> BVar s b -> BVar s c
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(o, [v, w])  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp2)  #193 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def liftOp3(o: Op[_coconut_typevar_A_6], v: T.Any, w: T.Any, u: T.Any) -> BVar[_coconut_typevar_A_6]:  #200 (line in Coconut source)
    """
    liftOp3 :: Reifies s W => Op '[a, b, c] d -> BVar s a -> BVar s b -> BVar s c -> BVar s d
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(o, [v, w, u])  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp3)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _asVar(v: T.Any) -> BVar[T.Any]:  #207 (line in Coconut source)
    if (_coconut.isinstance)(v, BVar):  #207 (line in Coconut source)
        return v  #207 (line in Coconut source)
    return _coconut_tail_call_of(constVar)(v)  #207 (line in Coconut source)


# Parts of variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asVar)  #207 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def viewVar(l: Lens, v: T.Any) -> BVar[T.Any]:  #213 (line in Coconut source)
    """
    viewVar :: Reifies s W => Lens' b a -> BVar s b -> BVar s a
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_viewed)(l, _asVar(v))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewVar)  #213 (line in Coconut source)


def _viewed(l: Lens, v: BVar[T.Any]) -> BVar[T.Any]:  #220 (line in Coconut source)
    # (the gradient is put into the one by the whole, which isn't made again for each part)
    _coconut_where_x_0 = view(l, v.primal)  #225 (line in Coconut source)


    return BVar(_coconut_where_x_0) if v.node is None else BVar(_coconut_where_x_0, v.level, _new_node(  #222 (line in Coconut source)
        [_Input(v.node, _coconut_partial(_plus_part, l, v.primal)),], lambda d: [d,]))  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_viewed)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _plus_part(l: Lens, whole: T.Any, so_far: T.Any, d: T.Any) -> T.Any:  #228 (line in Coconut source)
    if so_far is _NOTHING:  #229 (line in Coconut source)
        return _coconut_tail_call_of(set)(l, d, zero(whole))  #229 (line in Coconut source)
    return _coconut_tail_call_of(over)(l, _coconut_complex_partial(add, {1: d}, 2, ()), so_far)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus_part)  #228 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def setVar(l: Lens, w: T.Any, v: T.Any) -> BVar[T.Any]:  #232 (line in Coconut source)
    """
    setVar :: Reifies s W => Lens' b a -> BVar s a -> BVar s b -> BVar s b
    """  #235 (line in Coconut source)
    if TYPE_CHECKING:  #236 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((set(l, x, whole), lambda d: [view(l, d), set(l, zero(view(l, whole)), d)])) for  #237 (line in Coconut source)
            [x, whole] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #236 (line in Coconut source)
    else:  #236 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #236 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_whole = _coconut_sentinel  #236 (line in Coconut source)
                x = _coconut_sentinel  #236 (line in Coconut source)
                whole = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #236 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([x, whole])', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #236 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #236 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([x, whole])', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #236 (line in Coconut source)
            _coconut_match_set_name_whole = _coconut_match_temp_6[1]  #236 (line in Coconut source)
            if _coconut_match_kwargs:  #236 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([x, whole])', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)
            x = _coconut_match_set_name_x  #236 (line in Coconut source)
            whole = _coconut_match_set_name_whole  #236 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #236 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([x, whole])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)
            return (set(l, x, whole), lambda d: [view(l, d), set(l, zero(view(l, whole)), d)])  #237 (line in Coconut source)

    return _coconut_tail_call_of(liftOp2)(Op(  #236 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((set(l, x, whole), lambda d: [view(l, d), set(l, zero(view(l, whole)), d)])) for  #237 (line in Coconut source)
        [x, whole] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #236 (line in Coconut source)
        , w, v)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setVar)  #232 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def overVar(l: Lens, func: _coconut.typing.Callable[[BVar[T.Any]], T.Any], v: T.Any) -> BVar[T.Any]:  #241 (line in Coconut source)
    """
    overVar :: Reifies s W => Lens' b a -> (BVar s a -> BVar s a) -> BVar s b -> BVar s b
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(setVar)(l, func(viewVar(l, v)), v)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overVar)  #241 (line in Coconut source)


def _parts(  #248 (line in Coconut source)
    v: BVar[T.Any],  #249 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #250 (line in Coconut source)
    joined: _coconut.typing.Callable[[T.List[T.Any]], T.Any]  #251 (line in Coconut source)
    ) -> T.List[BVar[T.Any]]:  #252 (line in Coconut source)
    """
    Variables for all of the parts of one, where joined makes the gradient by the whole from
    those by each part, which happens only once.
    """  #256 (line in Coconut source)
    _coconut_where_parts_0 = list(xs)  #261 (line in Coconut source)
    _coconut_where_whole_0 = _new_node(  #262 (line in Coconut source)
        [_Input(v.node, _plus),],  #263 (line in Coconut source)
        lambda found: [  #264 (line in Coconut source)
            joined(  #265 (line in Coconut source)
                [found[i] if i in found else zero(x) for i, x in enumerate(_coconut_where_parts_0)]),]  #266 (line in Coconut source)
        ) if v.node is not None else T.cast(T.Any, None)  #269 (line in Coconut source)


    return [BVar(x) for x in _coconut_where_parts_0] if v.node is None else [  #257 (line in Coconut source)
        BVar(x, v.level, _new_node([_Input(_coconut_where_whole_0, _coconut_partial(_plus_one_of, i)),], lambda d: [d,]))  #258 (line in Coconut source)
        for i, x in enumerate(_coconut_where_parts_0)]  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #248 (line in Coconut source)


def _plus_one_of(i: int, so_far: T.Any, d: T.Any) -> T.Any:  #272 (line in Coconut source)
    return {i: d} if so_far is _NOTHING else ident(so_far, side_effect=_coconut_complex_partial(_put, {1: i, 2: d}, 3, ()))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus_one_of)  #272 (line in Coconut source)


def _put(found: T.Dict[int, T.Any], i: int, d: T.Any) -> None:  #276 (line in Coconut source)
    found[i] = _plus(found.get(i, _NOTHING), d)  # NOQA (only _gradients has this)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #276 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def sequenceVar(v: T.Any) -> T.Any:  #280 (line in Coconut source)
    """
    sequenceVar :: (Traversable t, Reifies s W) => BVar s (t a) -> t (BVar s a)
    -- the variables of all of the elements of one
    """  #284 (line in Coconut source)
    _coconut_where_w_0 = _asVar(v)  #286 (line in Coconut source)
    _coconut_where_x_1 = splitBV(_coconut_where_w_0.primal)  #287 (line in Coconut source)


    return _coconut_tail_call_of(refilled)(_coconut_where_x_1, _parts(_coconut_where_w_0, elements(_coconut_where_x_1), _coconut_partial(refilled, _coconut_where_x_1)))  #285 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceVar)  #280 (line in Coconut source)


def refilled(x: T.Any, ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #290 (line in Coconut source)
    """A Traversable with other elements."""  #291 (line in Coconut source)
    _coconut_where_new_1 = list(ys)  #293 (line in Coconut source)


    return mapAccumL(lambda i, _: (i + 1, _coconut_where_new_1[i]), 0, x)[1]  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(refilled)  #290 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def collectVar(vs: T.Any) -> BVar[T.Any]:  #296 (line in Coconut source)
    """
    collectVar :: (Foldable t, Functor t, Reifies s W) => t (BVar s a) -> BVar s (t a)
    -- the other way around from sequenceVar
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(Op(lambda xs: (refilled(vs, xs), lambda d: (  #301 (line in Coconut source)
        new for _, new in zip(xs, [*elements(d), *map(zero, xs[len(elements(d)):])]))))  #302 (line in Coconut source)
        , elements(vs))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collectVar)  #296 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def toListOfVar(t: Traversal, v: T.Any) -> T.List[BVar[T.Any]]:  #306 (line in Coconut source)
    """
    toListOfVar :: Reifies s W => Traversal' b a -> BVar s b -> [BVar s a]
    """  #309 (line in Coconut source)
    _coconut_where_w_1 = _asVar(v)  #311 (line in Coconut source)


    return _coconut_tail_call_of(_parts)(_coconut_where_w_1, toListOf(t, _coconut_where_w_1.primal), lambda ds: set(partsOf(t), ds, zero(_coconut_where_w_1.primal)))  #310 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListOfVar)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def previewVar(t: Traversal, v: T.Any) -> Maybe[BVar[T.Any]]:  #314 (line in Coconut source)
    """
    previewVar :: Reifies s W => Traversal' b a -> BVar s b -> Maybe (BVar s a)
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(toListOfVar(t, v))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(previewVar)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def coerceVar(there: T.Any, back: T.Any, v: T.Any) -> BVar[T.Any]:  #321 (line in Coconut source)
    """
    coerceVar :: Coercible a b => BVar s a -> BVar s b
    -- there is the type to go to, and back the one that v is of
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(opCoerce(there, back), v)  #326 (line in Coconut source)


# Records of variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coerceVar)  #321 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def splitBV(v: T.Any) -> T.Any:  #332 (line in Coconut source)
        """
    splitBV :: … => BVar s (z f) -> z (BVar s)
    -- a data type, tuple, list, or mapping whose fields or elements are variables
    """  #332 (line in Coconut source)

        _coconut_case_v_0 = v  #338 (line in Coconut source)
        if not (_coconut.isinstance)(_coconut_case_v_0, BVar):  #338 (line in Coconut source)
            return _coconut_case_v_0  #338 (line in Coconut source)
        return _split(v, v.primal)  #339 (line in Coconut source)


else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #332 (line in Coconut source)
    def splitBV(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """
    splitBV :: … => BVar s (z f) -> z (BVar s)
    -- a data type, tuple, list, or mapping whose fields or elements are variables
    """  #332 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #332 (line in Coconut source)
        if not _coconut_match_check_1:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #338 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_7  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_1 = True  #338 (line in Coconut source)
            if _coconut_match_check_1:  #338 (line in Coconut source)
                v = _coconut_match_set_name_v  #338 (line in Coconut source)
                if not (_coconut.isinstance)(v, BVar):  #338 (line in Coconut source)

                    return v  #338 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    _coconut_match_check_1 = False  #338 (line in Coconut source)

        if not _coconut_match_check_1:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #339 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_8  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_1 = True  #339 (line in Coconut source)
            if _coconut_match_check_1:  #339 (line in Coconut source)
                v = _coconut_match_set_name_v  #339 (line in Coconut source)

                return _coconut_tail_call_of(_split)(v, v.primal)  #339 (line in Coconut source)



        if _coconut_match_check_1 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def splitBV', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)




if TYPE_CHECKING:  #342 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    def _split(v: BVar[T.Any], x: T.Any) -> T.Any:  #342 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #344 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #344 (line in Coconut source)
            _coconut_case_x_0 = x  #344 (line in Coconut source)
            return _split(v, splitBV(_coconut_case_x_0))  #344 (line in Coconut source)
        _coconut_case_item_0 = x  #345 (line in Coconut source)
        if _coconut.bool():  #345 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #345 (line in Coconut source)
            return makedata(  #345 (line in Coconut source)
                type(_coconut_case_x_1), *_parts(v, _coconut_case_x_1, lambda ds: makedata(type(_coconut_case_x_1), *ds)))  #346 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #348 (line in Coconut source)
        return refilled(_coconut_case_x_2, _parts(v, elements(_coconut_case_x_2), _coconut_partial(refilled, _coconut_case_x_2)))  #348 (line in Coconut source)


else:  #342 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    @_coconut_match_params('0 v, x', {"v": 'BVar[T.Any]', "x": 'T.Any', "return": 'T.Any'})  #342 (line in Coconut source)
    def _split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #342 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #342 (line in Coconut source)
        while True:  #342 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #342 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #342 (line in Coconut source)
            if not _coconut_match_check_2:  #344 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #344 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_9  #344 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_10, BVar):  #344 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_2 = True  #344 (line in Coconut source)
                if _coconut_match_check_2:  #344 (line in Coconut source)
                    v = _coconut_match_set_name_v  #344 (line in Coconut source)
                    x = _coconut_match_set_name_x  #344 (line in Coconut source)

                    try:  #344 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #344 (line in Coconut source)
                    except _coconut.NameError:  #344 (line in Coconut source)
                        _coconut_tre_check_0 = False  #344 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #344 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(v, splitBV(x))  #344 (line in Coconut source)
                        continue  #344 (line in Coconut source)
                    else:  #344 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(v, splitBV(x))  #344 (line in Coconut source)


            if not _coconut_match_check_2:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #345 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #345 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_11  #345 (line in Coconut source)
                    if (_is_data)(_coconut_match_temp_12):  #345 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_2 = True  #345 (line in Coconut source)
                if _coconut_match_check_2:  #345 (line in Coconut source)
                    v = _coconut_match_set_name_v  #345 (line in Coconut source)
                    x = _coconut_match_set_name_x  #345 (line in Coconut source)

                    return makedata(  #345 (line in Coconut source)
                        type(x), *_parts(v, x, lambda ds: makedata(type(x), *ds)))  #346 (line in Coconut source)

            if not _coconut_match_check_2:  #348 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #348 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #348 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_13  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #348 (line in Coconut source)
                    if not _coconut_match_kwargs:  #348 (line in Coconut source)
                        _coconut_match_check_2 = True  #348 (line in Coconut source)
                if _coconut_match_check_2:  #348 (line in Coconut source)
                    v = _coconut_match_set_name_v  #348 (line in Coconut source)
                    x = _coconut_match_set_name_x  #348 (line in Coconut source)

                    return _coconut_tail_call_of(refilled)(x, _parts(v, elements(x), _coconut_partial(refilled, x)))  #348 (line in Coconut source)



            if _coconut_match_check_2 is False:  #342 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _split', _coconut_match_args, _coconut_match_kwargs)  #342 (line in Coconut source)
            return None  #342 (line in Coconut source)

    _coconut_recursive_func_0 = _split  #342 (line in Coconut source)



@_coconut_tco  #351 (line in Coconut source)
def joinBV(z: T.Any) -> BVar[T.Any]:  #351 (line in Coconut source)
    """
    joinBV :: … => z (BVar s) -> BVar s (z f)
    -- the variable of a whole whose parts are variables, however deep they are in it
    """  #355 (line in Coconut source)
    if (_coconut.isinstance)(z, BVar):  #356 (line in Coconut source)
        return z  #356 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(Op(lambda xs: (_joined(iter(xs), z), lambda d: _at_variables(z, d))), _variables(z))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinBV)  #351 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    def _variables(z: T.Any) -> T.List[T.Any]:  #361 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #363 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_2):  #363 (line in Coconut source)
            _coconut_case_z_0 = z  #363 (line in Coconut source)
            return [_coconut_case_z_0,]  #363 (line in Coconut source)
        return [v for part in _children(z) for v in _variables(part)]  #364 (line in Coconut source)


else:  #361 (line in Coconut source)
    @_coconut_match_params('0 z', {"z": 'T.Any', "return": 'T.List[T.Any]'})  #361 (line in Coconut source)
    def _variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #361 (line in Coconut source)
        if not _coconut_match_check_3:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #363 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #363 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, BVar):  #363 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_15  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_3 = True  #363 (line in Coconut source)
            if _coconut_match_check_3:  #363 (line in Coconut source)
                z = _coconut_match_set_name_z  #363 (line in Coconut source)

                return [z,]  #363 (line in Coconut source)

        if not _coconut_match_check_3:  #364 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #364 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #364 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_16  #364 (line in Coconut source)
                if not _coconut_match_kwargs:  #364 (line in Coconut source)
                    _coconut_match_check_3 = True  #364 (line in Coconut source)
            if _coconut_match_check_3:  #364 (line in Coconut source)
                z = _coconut_match_set_name_z  #364 (line in Coconut source)

                return [v for part in _children(z) for v in _variables(part)]  #364 (line in Coconut source)



        if _coconut_match_check_3 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variables', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




if TYPE_CHECKING:  #367 (line in Coconut source)
    def _at_variables(z: T.Any, d: T.Any) -> T.List[T.Any]:  #367 (line in Coconut source)
        """The parts of d where there are variables in z."""  #367 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #370 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_3):  #370 (line in Coconut source)
            _coconut_case_z_1 = z  #370 (line in Coconut source)
            return [d,]  #370 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #371 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_4):  #372 (line in Coconut source)
            _coconut_case_z_2 = z  #372 (line in Coconut source)
            return [x for key, part in _coconut_case_z_2.items() for x in _at_variables(part, d[key])]  #372 (line in Coconut source)
        return [  #374 (line in Coconut source)
            x  #375 (line in Coconut source)
            for part, of_it in zip(_children(z), _children(d))  #376 (line in Coconut source)
            for x in _at_variables(part, of_it)]  #377 (line in Coconut source)


else:  #367 (line in Coconut source)
    @_coconut_match_params('0 z, d', {"z": 'T.Any', "d": 'T.Any', "return": 'T.List[T.Any]'})  #367 (line in Coconut source)
    def _at_variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)
        """The parts of d where there are variables in z."""  #367 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #367 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #367 (line in Coconut source)
        if not _coconut_match_check_4:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #370 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #370 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_17, BVar):  #370 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_17  #370 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_18  #370 (line in Coconut source)
                    if not _coconut_match_kwargs:  #370 (line in Coconut source)
                        _coconut_match_check_4 = True  #370 (line in Coconut source)
            if _coconut_match_check_4:  #370 (line in Coconut source)
                z = _coconut_match_set_name_z  #370 (line in Coconut source)
                d = _coconut_match_set_name_d  #370 (line in Coconut source)

                return [d,]  #370 (line in Coconut source)

        if not _coconut_match_check_4:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #371 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #371 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, T.Mapping):  #371 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_19  #371 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_20  #371 (line in Coconut source)
                    if not _coconut_match_kwargs:  #371 (line in Coconut source)
                        _coconut_match_check_4 = True  #371 (line in Coconut source)
            if _coconut_match_check_4:  #371 (line in Coconut source)
                z = _coconut_match_set_name_z  #371 (line in Coconut source)
                d = _coconut_match_set_name_d  #371 (line in Coconut source)

                return [x for key, part in z.items() for x in _at_variables(part, d[key])]  #372 (line in Coconut source)

        if not _coconut_match_check_4:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #374 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #374 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #374 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_21  #374 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_22  #374 (line in Coconut source)
                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                    _coconut_match_check_4 = True  #374 (line in Coconut source)
            if _coconut_match_check_4:  #374 (line in Coconut source)
                z = _coconut_match_set_name_z  #374 (line in Coconut source)
                d = _coconut_match_set_name_d  #374 (line in Coconut source)

                return [x  #375 (line in Coconut source)
                    for part, of_it in zip(_children(z), _children(d))  #376 (line in Coconut source)
                    for x in _at_variables(part, of_it)]  #377 (line in Coconut source)



        if _coconut_match_check_4 is False:  #367 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _at_variables', _coconut_match_args, _coconut_match_kwargs)  #367 (line in Coconut source)




if TYPE_CHECKING:  #381 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    def _joined(xs: T.Any, z: T.Any) -> T.Any:  #381 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(BVar, _coconut.typing.cast(BVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #383 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_5):  #383 (line in Coconut source)
            _coconut_case_z_3 = z  #383 (line in Coconut source)
            return next(xs)  #383 (line in Coconut source)
        _coconut_case_z_4 = z  #384 (line in Coconut source)
        if not _variables(_coconut_case_z_4):  #384 (line in Coconut source)
            return _coconut_case_z_4  #384 (line in Coconut source)
        _coconut_case_item_1 = z  #385 (line in Coconut source)
        if _coconut.bool():  #385 (line in Coconut source)
            _coconut_case_z_5 = _coconut_sentinel  #385 (line in Coconut source)
            return makedata(type(_coconut_case_z_5), *[_joined(xs, part) for part in _coconut_case_z_5])  #385 (line in Coconut source)
        _coconut_case_z_6 = _coconut_sentinel  #386 (line in Coconut source)
        return refilled(_coconut_case_z_6, [_joined(xs, part) for part in _children(_coconut_case_z_6)])  #386 (line in Coconut source)


else:  #381 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    @_coconut_match_params('0 xs, z', {"xs": 'T.Any', "z": 'T.Any', "return": 'T.Any'})  #381 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #381 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #381 (line in Coconut source)
        if not _coconut_match_check_5:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #383 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #383 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_23  #383 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_24, BVar):  #383 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_24  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_5 = True  #383 (line in Coconut source)
            if _coconut_match_check_5:  #383 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #383 (line in Coconut source)
                z = _coconut_match_set_name_z  #383 (line in Coconut source)

                return next(xs)  #383 (line in Coconut source)

        if not _coconut_match_check_5:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #384 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_25  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_5 = True  #384 (line in Coconut source)
            if _coconut_match_check_5:  #384 (line in Coconut source)
                z = _coconut_match_set_name_z  #384 (line in Coconut source)
                if not _variables(z):  #384 (line in Coconut source)

                    return z  #384 (line in Coconut source)
                else:  #384 (line in Coconut source)
                    _coconut_match_check_5 = False  #384 (line in Coconut source)

        if not _coconut_match_check_5:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #385 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #385 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_26  #385 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_27):  #385 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_27  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_5 = True  #385 (line in Coconut source)
            if _coconut_match_check_5:  #385 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #385 (line in Coconut source)
                z = _coconut_match_set_name_z  #385 (line in Coconut source)

                return makedata(type(z), *[_joined(xs, part) for part in z])  #385 (line in Coconut source)

        if not _coconut_match_check_5:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #386 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #386 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_28  #386 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_29  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_5 = True  #386 (line in Coconut source)
            if _coconut_match_check_5:  #386 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #386 (line in Coconut source)
                z = _coconut_match_set_name_z  #386 (line in Coconut source)

                return _coconut_tail_call_of(refilled)(z, [_joined(xs, part) for part in _children(z)])  #386 (line in Coconut source)



        if _coconut_match_check_5 is False:  #381 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)




if TYPE_CHECKING:  #389 (line in Coconut source)
    @_coconut_tco  #389 (line in Coconut source)
    def _children(z: T.Any) -> T.List[T.Any]:  #389 (line in Coconut source)

        _coconut_case_item_2 = z  #391 (line in Coconut source)
        if _coconut.bool():  #391 (line in Coconut source)
            _coconut_case_z_7 = _coconut_sentinel  #391 (line in Coconut source)
            return []  #391 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #392 (line in Coconut source)
        if _coconut.is_instance(z, _coconut_case_instance_6):  #392 (line in Coconut source)
            _coconut_case_z_8 = _coconut_sentinel  #392 (line in Coconut source)
            return list(_coconut_case_z_8.values())  #392 (line in Coconut source)
        _coconut_case_item_3 = z  #393 (line in Coconut source)
        if _coconut.bool():  #393 (line in Coconut source)
            _coconut_case_z_9 = _coconut_sentinel  #393 (line in Coconut source)
            return list(_coconut_case_z_9)  #393 (line in Coconut source)
        _coconut_case_z_10 = _coconut_sentinel  #394 (line in Coconut source)
        if (hasattr)(_coconut_case_z_10, "__iter__"):  #394 (line in Coconut source)
            return elements(_coconut_case_z_10)  #394 (line in Coconut source)
        return []  #395 (line in Coconut source)


# Running it all:


else:  #389 (line in Coconut source)
    @_coconut_tco  #389 (line in Coconut source)
    @_coconut_match_params('0 z', {"z": 'T.Any', "return": 'T.List[T.Any]'})  #389 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #389 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #389 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #389 (line in Coconut source)
        if not _coconut_match_check_6:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #391 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_30, (str, bytes)):  #391 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_30  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_6 = True  #391 (line in Coconut source)
            if _coconut_match_check_6:  #391 (line in Coconut source)
                z = _coconut_match_set_name_z  #391 (line in Coconut source)

                return []  #391 (line in Coconut source)

        if not _coconut_match_check_6:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #392 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, T.Mapping):  #392 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_31  #392 (line in Coconut source)
                    if not _coconut_match_kwargs:  #392 (line in Coconut source)
                        _coconut_match_check_6 = True  #392 (line in Coconut source)
            if _coconut_match_check_6:  #392 (line in Coconut source)
                z = _coconut_match_set_name_z  #392 (line in Coconut source)

                return list(z.values())  #392 (line in Coconut source)

        if not _coconut_match_check_6:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #393 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_32):  #393 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_32  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_6 = True  #393 (line in Coconut source)
            if _coconut_match_check_6:  #393 (line in Coconut source)
                z = _coconut_match_set_name_z  #393 (line in Coconut source)

                return list(z)  #393 (line in Coconut source)

        if not _coconut_match_check_6:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #394 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_33  #394 (line in Coconut source)
                if not _coconut_match_kwargs:  #394 (line in Coconut source)
                    _coconut_match_check_6 = True  #394 (line in Coconut source)
            if _coconut_match_check_6:  #394 (line in Coconut source)
                z = _coconut_match_set_name_z  #394 (line in Coconut source)
                if (hasattr)(z, "__iter__"):  #394 (line in Coconut source)

                    return _coconut_tail_call_of(elements)(z)  #394 (line in Coconut source)
                else:  #394 (line in Coconut source)
                    _coconut_match_check_6 = False  #394 (line in Coconut source)

        if not _coconut_match_check_6:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 1:  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_6 = True  #395 (line in Coconut source)
            if _coconut_match_check_6:  #395 (line in Coconut source)

                return []  #395 (line in Coconut source)






        if _coconut_match_check_6 is False:  #389 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)




def backpropWithN(  #401 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[BVar[T.Any]]], T.Any],  #402 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]) -> (  #403 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.List[T.Any]])]):  #404 (line in Coconut source)
    """
    backpropWithN ::
        (forall s. Reifies s W => Rec (BVar s) as -> BVar s b) -> Rec Identity as
            -> (b, b -> Rec Identity as)
    -- the result, and a function from the gradient by it to the gradients by the arguments
    """  #410 (line in Coconut source)
    _coconut_where_level_1 = new_level()  #412 (line in Coconut source)
    _coconut_where_inputs_0 = [BVar(x, _coconut_where_level_1, _new_node([], const([]))) for x in xs]  #413 (line in Coconut source)
    _coconut_where_v_0 = joinBV(func(_coconut_where_inputs_0))  #414 (line in Coconut source)


    return (_result(_coconut_where_level_1, _coconut_where_v_0), _coconut_partial(_by_inputs, _coconut_where_inputs_0, _coconut_where_v_0))  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpropWithN)  #401 (line in Coconut source)


def _result(level: int, v: BVar[T.Any]) -> T.Any:  #417 (line in Coconut source)
    return v.primal if _is_of(level, v) else v  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #417 (line in Coconut source)


def _by_inputs(inputs: T.List[BVar[T.Any]], v: BVar[T.Any], d: T.Any) -> T.List[T.Any]:  #420 (line in Coconut source)
    _coconut_where_found_0 = (  #426 (line in Coconut source)
        _gradients(v.node, d)  #427 (line in Coconut source)
        if v.node is not None and v.level == inputs[0].level  #428 (line in Coconut source)
        else {})  #429 (line in Coconut source)


    return [  #421 (line in Coconut source)
        _coconut_where_found_0[place] if place in _coconut_where_found_0 else zero(x.primal)  #422 (line in Coconut source)
        for x in inputs  #423 (line in Coconut source)
        for place in (T.cast(_Node, x.node).place,)]  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_inputs)  #420 (line in Coconut source)


__all__ = [  #433 (line in Coconut source)
    "BVar",  #434 (line in Coconut source)
    "constVar",  #435 (line in Coconut source)
    "auto",  #436 (line in Coconut source)
    "liftOp",  #437 (line in Coconut source)
    "liftOp1",  #438 (line in Coconut source)
    "liftOp2",  #439 (line in Coconut source)
    "liftOp3",  #440 (line in Coconut source)
    "viewVar",  #441 (line in Coconut source)
    "setVar",  #442 (line in Coconut source)
    "overVar",  #443 (line in Coconut source)
    "sequenceVar",  #444 (line in Coconut source)
    "refilled",  #445 (line in Coconut source)
    "collectVar",  #446 (line in Coconut source)
    "toListOfVar",  #447 (line in Coconut source)
    "previewVar",  #448 (line in Coconut source)
    "coerceVar",  #449 (line in Coconut source)
    "splitBV",  #450 (line in Coconut source)
    "joinBV",  #451 (line in Coconut source)
    "backpropWithN"]  #452 (line in Coconut source)
