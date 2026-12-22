#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa030dc85

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Control/Lens/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Internal: what optics are made of.

An optic is a function k => (s => f t): given k, a function from a focus
to a value in some Functor (an Applicative, for a traversal), it rebuilds
the whole structure in that functor. What an optic does is up to the
functor: Identity updates the foci, Const gets one, Foci collects them all
(lazily), and State replaces them one by one.

k can also be a Profunctor other than a function: Indexed is a function
that takes the focus's index too, and the ones that isos and prisms use
(Tagged, Exchange, and Market) let them be turned around.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.instances import instance  #17 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import pure_as  #18 (line in Coconut source)
from prelude.base.classes import Polymorphic  #18 (line in Coconut source)
from prelude.base.classes import Pure  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.newtype import Wrapper  #21 (line in Coconut source)
from prelude.Control.Lens.Type import Optic  #22 (line in Coconut source)
from prelude.Control.Monad.State import state  #23 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #23 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #24 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #25 (line in Coconut source)


# Functors:


def run_identity(x: T.Any) -> T.Any:  #31 (line in Coconut source)
    return ((asTypeOf)(x, Identity(None))).runIdentity  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_identity)  #31 (line in Coconut source)


class _coconut_union_Foci(_coconut.union_base):  #35 (line in Coconut source)
    """
    The foci of a fold, as a lazy tree: an Applicative that only collects
    what it's given, so that a fold can stop early, or never end.
    """  #39 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoFoci], _coconut.typing.Type[Focus], _coconut.typing.Type[Both], _coconut.typing.Type[Lazily], _coconut.typing.Type[Remaining]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Foci]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('NoFoci', 'Focus', 'Both', 'Lazily', 'Remaining')  #35 (line in Coconut source)

    def __fmap__(self: Foci, func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
        return self  #46 (line in Coconut source)


    def __contramap__(self: Foci, func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
        return self  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __pure__(x: T.Any) -> T.Any:  #51 (line in Coconut source)
        return NoFoci()  #51 (line in Coconut source)


    def __ap__(self: Foci, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return Both(self, other)  #53 (line in Coconut source)


    def __mappend__(self: Foci, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return Both(self, other)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __mempty__() -> T.Any:  #58 (line in Coconut source)
        return NoFoci()  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Foci'))(_coconut_union_Foci)  #35 (line in Coconut source)
class NoFoci(_coconut_union_Foci, _coconut.collections.namedtuple("NoFoci", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Focus(_coconut_union_Foci, _coconut.typing.NamedTuple("Focus", [("x", 'T.Any')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('x',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        x: T.Any  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #41 (line in Coconut source)
class Both(_coconut_union_Foci, _coconut.typing.NamedTuple("Both", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('left', 'right')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        left: T.Any  #42 (line in Coconut source)
        right: T.Any  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #42 (line in Coconut source)
class Lazily(_coconut_union_Foci, _coconut.typing.NamedTuple("Lazily", [("trees", '_coconut.typing.Iterable[T.Any]')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('trees',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        trees: _coconut.typing.Iterable[T.Any]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trees,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trees',))  #43 (line in Coconut source)
class Remaining(_coconut_union_Foci, _coconut.typing.NamedTuple("Remaining", [("trees", 'T.Iterator[T.Any]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('trees',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        trees: T.Iterator[T.Any]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trees,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trees',))  #44 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    Foci = NoFoci | Focus | Both | Lazily | Remaining  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_Foci.__union_variants__ = (NoFoci, Focus, Both, Lazily, Remaining)  #35 (line in Coconut source)
    _coconut_union_Foci.__union__ = _coconut_union_Foci  #35 (line in Coconut source)
    Foci = _coconut_union_Foci  #35 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _next_focus(stack: T.Any) -> T.Any:  #61 (line in Coconut source)
    while True:  #61 (line in Coconut source)
        if not stack:  #62 (line in Coconut source)
            return None  #63 (line in Coconut source)
        top, rest = stack  #64 (line in Coconut source)
        _coconut_case_match_to_0 = top  #65 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #66 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
            x = _coconut_sentinel  #66 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Focus):  #66 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Focus and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Focus, 'Focus', 1)  #66 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #66 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #66 (line in Coconut source)
                _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0:  #66 (line in Coconut source)
            x = _coconut_match_set_name_x  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
            return (x, rest)  #67 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #68 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #68 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #68 (line in Coconut source)
                left = _coconut_sentinel  #68 (line in Coconut source)
                right = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Both):  #68 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Both and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Both, 'Both', 2)  #68 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #68 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_1[0]  #68 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_1[1]  #68 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_case_match_check_0:  #68 (line in Coconut source)
                left = _coconut_match_set_name_left  #68 (line in Coconut source)
                right = _coconut_match_set_name_right  #68 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
                try:  #69 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #69 (line in Coconut source)
                except _coconut.NameError:  #69 (line in Coconut source)
                    _coconut_tre_check_0 = False  #69 (line in Coconut source)
                if _coconut_tre_check_0:  #69 (line in Coconut source)
                    (stack,) = ((left, (right, rest)),)  #69 (line in Coconut source)
                    continue  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)((left, (right, rest)))  #69 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #70 (line in Coconut source)
            _coconut_case_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_case_match_check_0:  #70 (line in Coconut source)
                _coconut_case_match_check_0 = False  #70 (line in Coconut source)
                if not _coconut_case_match_check_0:  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, NoFoci):  #70 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NoFoci and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, NoFoci, 'NoFoci', 0)  #70 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #70 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #70 (line in Coconut source)

                if not _coconut_case_match_check_0:  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #70 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  #70 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #70 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #70 (line in Coconut source)

                if not _coconut_case_match_check_0:  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Blank):  #70 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Blank, 'Blank', 0)  #70 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #70 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #70 (line in Coconut source)


            if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
                try:  #71 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #71 (line in Coconut source)
                except _coconut.NameError:  #71 (line in Coconut source)
                    _coconut_tre_check_0 = False  #71 (line in Coconut source)
                if _coconut_tre_check_0:  #71 (line in Coconut source)
                    (stack,) = (rest,)  #71 (line in Coconut source)
                    continue  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)(rest)  #71 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #72 (line in Coconut source)
                trees = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Lazily):  #72 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Lazily and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Lazily, 'Lazily', 1)  #72 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #72 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_5[0]  #72 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_case_match_check_0:  #72 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #72 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
                try:  #73 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #73 (line in Coconut source)
                except _coconut.NameError:  #73 (line in Coconut source)
                    _coconut_tre_check_0 = False  #73 (line in Coconut source)
                if _coconut_tre_check_0:  #73 (line in Coconut source)
                    (stack,) = ((Remaining(iter(trees)), rest),)  #73 (line in Coconut source)
                    continue  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)((Remaining(iter(trees)), rest))  #73 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #74 (line in Coconut source)
                trees = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Remaining):  #74 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Remaining and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Remaining, 'Remaining', 1)  #74 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #74 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_6[0]  #74 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_case_match_check_0:  #74 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #74 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
                tree = next(trees, None)  #75 (line in Coconut source)
                try:  #76 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #76 (line in Coconut source)
                except _coconut.NameError:  #76 (line in Coconut source)
                    _coconut_tre_check_0 = False  #76 (line in Coconut source)
                if _coconut_tre_check_0:  #76 (line in Coconut source)
                    (stack,) = (rest if tree is None else (tree, stack),)  #76 (line in Coconut source)
                    continue  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)(rest if tree is None else (tree, stack))  #76 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
            raise TypeError("expected a Fold, but it gave a {_coconut_format_0}".format(_coconut_format_0=(type(top).__name__)))  #78 (line in Coconut source)
        return None  #61 (line in Coconut source)

_coconut_recursive_func_0 = _next_focus  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_focus)  #61 (line in Coconut source)


def in_order(tree: T.Any) -> T.Iterator[T.Any]:  #81 (line in Coconut source)
    """The foci in a tree, lazily, from left to right (only once, since the tree can contain iterators)."""  #82 (line in Coconut source)
    return (iter)(unfold(_next_focus, (tree, ())))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_order)  #81 (line in Coconut source)


@instance(Const)  #86 (line in Coconut source)
class _ConstContravariant():  #87 (line in Coconut source)
    def __contramap__(self, func: T.Any) -> T.Any:  #88 (line in Coconut source)
        return self  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)

_READ_ONLY = "a Getter or a Fold can only be read from, not used to set or traverse"  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _contravariant(x: T.Any) -> bool:  #94 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        return (isinstance)(x, (Const, Foci)) or (defines)(x, "__contramap__")  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, (Const, Foci))  #95 (line in Coconut source)
        if _coconut_tail_operand_0:  #95 (line in Coconut source)
            return _coconut_tail_operand_0  #95 (line in Coconut source)
        return _coconut_tail_call_of((defines))(x, "__contramap__")  #95 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contravariant)  #94 (line in Coconut source)


class Blank(_coconut.collections.namedtuple("Blank", ()), Polymorphic):  #98 (line in Coconut source)
    """
    What a Fold with no foci gives before it's known what functor it's in:
    like pure(x), but there's no x, since it could only be read from.
    """  #102 (line in Coconut source)

    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ()  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

    @_coconut_tco  #104 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #104 (line in Coconut source)
        if not _contravariant(example):  #105 (line in Coconut source)
            raise TypeError(_READ_ONLY)  #106 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)((), example)  #107 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #109 (line in Coconut source)
        return self  #109 (line in Coconut source)


    def __ap__(self, other: T.Any) -> T.Any:  #111 (line in Coconut source)
        return self  #111 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #113 (line in Coconut source)
        return self  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)

if TYPE_CHECKING:  #116 (line in Coconut source)
    def phantom(x: T.Any) -> T.Any:  #116 (line in Coconut source)
        """
    phantom :: (Functor f, Contravariant f) => f a -> f b
    -- x, as long as it's in a functor that ignores what it holds, as a
    --  Getter or Fold needs, since there's no way to put a new value back
    """  #116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #116 (line in Coconut source)
    def phantom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    phantom :: (Functor f, Contravariant f) => f a -> f b
    -- x, as long as it's in a functor that ignores what it holds, as a
    --  Getter or Fold needs, since there's no way to put a new value back
    """  #116 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #116 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #123 (line in Coconut source)
                x = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                if (_contravariant)(_coconut_match_temp_7):  #123 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)

                return x  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                x = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Polymorphic):  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)

                return Blank()  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)

                raise TypeError(_READ_ONLY)  #126 (line in Coconut source)



        if _coconut_match_check_0 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def phantom:', _coconut_match_args)  #116 (line in Coconut source)




_end = object()  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _gather(results: T.Iterator[T.Any], pures: T.Any) -> T.Any:  #132 (line in Coconut source)
    first = next(results, _end)  #133 (line in Coconut source)
    before = lambda: list((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), pures))))[::-1]  #134 (line in Coconut source)
    _coconut_case_match_to_1 = first  #135 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #136 (line in Coconut source)
    _coconut_case_match_check_1 = True  #136 (line in Coconut source)
    if _coconut_case_match_check_1:  #136 (line in Coconut source)
        _coconut_case_match_check_1 = False  #136 (line in Coconut source)
        if not _coconut_case_match_check_1:  #136 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Pure):  #136 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  #136 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #136 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #136 (line in Coconut source)

        if not _coconut_case_match_check_1:  #136 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Blank):  #136 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_1, Blank, 'Blank', 0)  #136 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #136 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #136 (line in Coconut source)


    if _coconut_case_match_check_1 is True:  #136 (line in Coconut source)
        return _coconut_tail_call_of(_gather)(results, (first, pures))  #137 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #138 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Foci):  #138 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Foci, 'Foci', 0)  #138 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #138 (line in Coconut source)
                _coconut_case_match_check_1 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #138 (line in Coconut source)
            return Both(first, Remaining(results))  #139 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #140 (line in Coconut source)
        _coconut_case_match_check_1 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_1 and not (first is _end):  #140 (line in Coconut source)
            _coconut_case_match_check_1 = False  #140 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                assert first is _end  #140 (line in Coconut source)
            return _coconut_tail_call_of(traverse)(ident, before())  #141 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #142 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(ident, [*before(), first, *results])  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gather)  #132 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def in_sequence(results: _coconut.typing.Iterable[T.Any]) -> T.Any:  #146 (line in Coconut source)
    """sequenceA(list(results)), except that it's lazy for a fold."""  #147 (line in Coconut source)
    return _coconut_tail_call_of(_gather)(iter(results), ())  #148 (line in Coconut source)


# Profunctors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_sequence)  #146 (line in Coconut source)


class Indexed(_coconut.typing.NamedTuple("Indexed", [("runIndexed", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')]), Wrapper):  #154 (line in Coconut source)
    """
    newtype Indexed i a b = Indexed {runIndexed :: i -> a -> b}
    -- an optic given an Indexed function calls it with each focus's index;
    --  an optic with no indices of its own passes on the ones from the
    --  optic outside it, so itraversed .. _1 has the indices of itraversed
    """  #160 (line in Coconut source)

    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('runIndexed',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        runIndexed: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIndexed,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Indexed:  #162 (line in Coconut source)
        return Indexed(  #162 (line in Coconut source)
            lambda i, x: g(self.runIndexed(i, f(x))))  #163 (line in Coconut source)


    def __first__(self) -> Indexed:  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_lambda_0 = (lambda i, _coconut_lambda_arg_1: ([((self.runIndexed(i, x), y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #166 (line in Coconut source)
        else:  #166 (line in Coconut source)
            @_coconut_match_params('2 i, _coconut_match_arg_1')  #166 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
                _coconut_match_check_1 = False  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #166 (line in Coconut source)
                    i = _coconut_sentinel  #166 (line in Coconut source)
                    x = _coconut_sentinel  #166 (line in Coconut source)
                    y = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #166 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #166 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #166 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_args[0]  #166 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #166 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #166 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12[1]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_1 = True  #166 (line in Coconut source)
                if _coconut_match_check_1:  #166 (line in Coconut source)
                    i = _coconut_match_set_name_i  #166 (line in Coconut source)
                    x = _coconut_match_set_name_x  #166 (line in Coconut source)
                    y = _coconut_match_set_name_y  #166 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #166 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __first__(self) -> Indexed = Indexed(def (i, (x, y)) => (self.runIndexed(i, x), y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #166 (line in Coconut source)
                if _coconut_match_check_1 is False:  #166 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __first__(self) -> Indexed = Indexed(def (i, (x, y)) => (self.runIndexed(i, x), y))', _coconut_match_args)  #166 (line in Coconut source)
                return (self.runIndexed(i, x), y)  #166 (line in Coconut source)

        return Indexed(((lambda i, _coconut_lambda_arg_1: ([((self.runIndexed(i, x), y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #166 (line in Coconut source)


    def __second__(self) -> Indexed:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_lambda_1 = (lambda i, _coconut_lambda_arg_1: ([((x, self.runIndexed(i, y))) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #168 (line in Coconut source)
        else:  #168 (line in Coconut source)
            @_coconut_match_params('2 i, _coconut_match_arg_1')  #168 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
                _coconut_match_check_2 = False  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #168 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #168 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #168 (line in Coconut source)
                    i = _coconut_sentinel  #168 (line in Coconut source)
                    x = _coconut_sentinel  #168 (line in Coconut source)
                    y = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #168 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #168 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_args[0]  #168 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #168 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #168 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #168 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13[1]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_2 = True  #168 (line in Coconut source)
                if _coconut_match_check_2:  #168 (line in Coconut source)
                    i = _coconut_match_set_name_i  #168 (line in Coconut source)
                    x = _coconut_match_set_name_x  #168 (line in Coconut source)
                    y = _coconut_match_set_name_y  #168 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #168 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __second__(self) -> Indexed = Indexed(def (i, (x, y)) => (x, self.runIndexed(i, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)
                if _coconut_match_check_2 is False:  #168 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __second__(self) -> Indexed = Indexed(def (i, (x, y)) => (x, self.runIndexed(i, y)))', _coconut_match_args)  #168 (line in Coconut source)
                return (x, self.runIndexed(i, y))  #168 (line in Coconut source)

        return Indexed(((lambda i, _coconut_lambda_arg_1: ([((x, self.runIndexed(i, y))) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #168 (line in Coconut source)


    def __left__(self) -> Indexed:  #170 (line in Coconut source)
        return Indexed(lambda i, e: either(lambda x: Left(self.runIndexed(i, x)), Right, e))  #170 (line in Coconut source)


    def __right__(self) -> Indexed:  #172 (line in Coconut source)
        return Indexed(lambda i, e: either(Left, lambda x: Right(self.runIndexed(i, x)), e))  #172 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIndexed',))  #172 (line in Coconut source)

class Exchange(_coconut.typing.NamedTuple("Exchange", [("there", '_coconut.typing.Callable[[T.Any], T.Any]'), ("back", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #175 (line in Coconut source)
    """
    data Exchange a b s t = Exchange (s -> a) (b -> t)
    -- the two directions of an Iso
    """  #179 (line in Coconut source)

    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('there', 'back')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        there: _coconut.typing.Callable[[T.Any], T.Any]  #175 (line in Coconut source)
        back: _coconut.typing.Callable[[T.Any], T.Any]  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (there, back,) = _coconut.data_field_getters(2)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Exchange:  #181 (line in Coconut source)
        return Exchange(_coconut_base_compose(f, (self.there, 0, False)), _coconut_base_compose(self.back, (g, 0, False)))  #181 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('there', 'back'))  #181 (line in Coconut source)

class Market(_coconut.typing.NamedTuple("Market", [("build", '_coconut.typing.Callable[[T.Any], T.Any]'), ("match_", '_coconut.typing.Callable[[T.Any], Either]')])):  #184 (line in Coconut source)
    """
    data Market a b s t = Market (b -> t) (s -> Either t a)
    -- the two directions of a Prism
    """  #188 (line in Coconut source)

    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('build', 'match_')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        build: _coconut.typing.Callable[[T.Any], T.Any]  #184 (line in Coconut source)
        match_: _coconut.typing.Callable[[T.Any], Either]  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (build, match_,) = _coconut.data_field_getters(2)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Market:  #190 (line in Coconut source)
        return Market(_coconut_base_compose(self.build, (g, 0, False)), _coconut_base_compose(f, (self.match_, 0, False), (_coconut_partial(either, _coconut_base_compose(g, (Left, 0, False)), Right), 0, False)))  #191 (line in Coconut source)


    def __left__(self) -> Market:  #193 (line in Coconut source)
        return Market(  #193 (line in Coconut source)
            _coconut_base_compose(self.build, (Left, 0, False)),  #194 (line in Coconut source)
            lambda e: either(lambda x: either(_coconut_base_compose(Left, (Left, 0, False)), Right, self.match_(x)), _coconut_base_compose(Right, (Left, 0, False)), e))  #195 (line in Coconut source)


    def __right__(self) -> Market:  #198 (line in Coconut source)
        return Market(  #198 (line in Coconut source)
            _coconut_base_compose(self.build, (Right, 0, False)),  #199 (line in Coconut source)
            lambda e: either(_coconut_base_compose(Left, (Left, 0, False)), lambda x: either(_coconut_base_compose(Right, (Left, 0, False)), Right, self.match_(x)), e))  #200 (line in Coconut source)


# Making optics:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('build', 'match_'))  #198 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def run_at(k: T.Any, i: T.Any, x: T.Any) -> T.Any:  #207 (line in Coconut source)
    """k(x), giving k the index i if it takes one."""  #208 (line in Coconut source)
    if (isinstance)(k, Indexed):  #209 (line in Coconut source)
        return _coconut_tail_call_of(k.runIndexed)(i, x)  #209 (line in Coconut source)
    return _coconut_tail_call_of(k)(x)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_at)  #207 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def applied(optic: Optic, k: T.Any, s: T.Any) -> T.Any:  #212 (line in Coconut source)
    """optic(k)(s) (the index is () if nothing in the optic has one)."""  #213 (line in Coconut source)
    return _coconut_tail_call_of(run_at)(optic(k), (), s)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applied)  #212 (line in Coconut source)


if TYPE_CHECKING:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def plain(run: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], k: T.Any) -> T.Any:  #217 (line in Coconut source)
        """
    The optic for run(k, s), a van Laarhoven traversal that has no indices
    of its own, applied to a profunctor.
    """  #217 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    @_coconut_match_params('0 run, k', {"run": '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]', "k": 'T.Any', "return": 'T.Any'})  #221 (line in Coconut source)
    def plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
        """
    The optic for run(k, s), a van Laarhoven traversal that has no indices
    of its own, applied to a profunctor.
    """  #217 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #217 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
        if not _coconut_match_check_3:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #223 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #223 (line in Coconut source)
                run = _coconut_sentinel  #223 (line in Coconut source)
                k = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #223 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #223 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, Indexed):  #223 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_14  #223 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_15  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_3 = True  #223 (line in Coconut source)
            if _coconut_match_check_3:  #223 (line in Coconut source)
                run = _coconut_match_set_name_run  #223 (line in Coconut source)
                k = _coconut_match_set_name_k  #223 (line in Coconut source)

                return Indexed(lambda i, s: run(_coconut_partial(k.runIndexed, i), s))  #223 (line in Coconut source)

        if not _coconut_match_check_3:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #224 (line in Coconut source)
                run = _coconut_sentinel  #224 (line in Coconut source)
                k = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #224 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #224 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_16  #224 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_17  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_3 = True  #224 (line in Coconut source)
            if _coconut_match_check_3:  #224 (line in Coconut source)
                run = _coconut_match_set_name_run  #224 (line in Coconut source)
                k = _coconut_match_set_name_k  #224 (line in Coconut source)
                if (defines)(k, "__wander__"):  #224 (line in Coconut source)

                    return _coconut_tail_call_of(method(k, "__wander__"))(lambda func: _coconut_partial(run, func))  #224 (line in Coconut source)
                else:  #224 (line in Coconut source)
                    _coconut_match_check_3 = False  #224 (line in Coconut source)

        if not _coconut_match_check_3:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #225 (line in Coconut source)
                run = _coconut_sentinel  #225 (line in Coconut source)
                k = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #225 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #225 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_18  #225 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_19  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_3 = True  #225 (line in Coconut source)
            if _coconut_match_check_3:  #225 (line in Coconut source)
                run = _coconut_match_set_name_run  #225 (line in Coconut source)
                k = _coconut_match_set_name_k  #225 (line in Coconut source)
                if callable(k):  #225 (line in Coconut source)

                    return _coconut_partial(run, k)  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut_match_check_3 = False  #225 (line in Coconut source)

        if not _coconut_match_check_3:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #226 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #226 (line in Coconut source)
                k = _coconut_sentinel  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #226 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_20  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_match_check_3:  #226 (line in Coconut source)
                k = _coconut_match_set_name_k  #226 (line in Coconut source)

                raise TypeError("expected an Iso or a Prism, since a {_coconut_format_0} can't go through any other optic".format(_coconut_format_0=(type(k).__name__)))  #227 (line in Coconut source)



        if _coconut_match_check_3 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def plain:', _coconut_match_args)  #217 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def withIndices(run: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], T.Any], T.Any], k: T.Any) -> T.Any:  #230 (line in Coconut source)
        """The optic for run(k, s), where k takes an index and then a focus, applied to a profunctor."""  #230 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('0 run, k', {"run": '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], T.Any], T.Any]', "k": 'T.Any', "return": 'T.Any'})  #231 (line in Coconut source)
    def withIndices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        """The optic for run(k, s), where k takes an index and then a focus, applied to a profunctor."""  #230 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #230 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #230 (line in Coconut source)
        if not _coconut_match_check_4:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #233 (line in Coconut source)
                run = _coconut_sentinel  #233 (line in Coconut source)
                k = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #233 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #233 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, Indexed):  #233 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_21  #233 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_22  #233 (line in Coconut source)
                    if not _coconut_match_kwargs:  #233 (line in Coconut source)
                        _coconut_match_check_4 = True  #233 (line in Coconut source)
            if _coconut_match_check_4:  #233 (line in Coconut source)
                run = _coconut_match_set_name_run  #233 (line in Coconut source)
                k = _coconut_match_set_name_k  #233 (line in Coconut source)

                return _coconut_partial(run, k.runIndexed)  #233 (line in Coconut source)

        if not _coconut_match_check_4:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #234 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #234 (line in Coconut source)
                run = _coconut_sentinel  #234 (line in Coconut source)
                k = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #234 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #234 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_23  #234 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_24  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_4 = True  #234 (line in Coconut source)
            if _coconut_match_check_4:  #234 (line in Coconut source)
                run = _coconut_match_set_name_run  #234 (line in Coconut source)
                k = _coconut_match_set_name_k  #234 (line in Coconut source)

                return _coconut_tail_call_of(plain)(lambda func, s: run(lambda _, x: func(x), s), k)  #234 (line in Coconut source)



        if _coconut_match_check_4 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withIndices:', _coconut_match_args)  #230 (line in Coconut source)




def together(run: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], T.Any], T.Any], *funcs: T.Any) -> T.Any:  #237 (line in Coconut source)
    """What to do with a structure given what several optics made of the same k."""  #238 (line in Coconut source)
    return (  #239 (line in Coconut source)
        _coconut_partial(run, funcs) if not any(((isinstance)(func, Indexed) for func in funcs))  #240 (line in Coconut source)
        else Indexed(lambda i, s: run([_coconut_partial(run_at, func, i) for func in funcs], s)))  #241 (line in Coconut source)


# Looking at and replacing all of an optic's foci at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(together)  #237 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def foci(optic: Optic, s: T.Any) -> _coconut.typing.Iterable[T.Any]:  #248 (line in Coconut source)
    """The foci of an optic, lazily."""  #249 (line in Coconut source)
    return _coconut_tail_call_of(in_order)(applied(optic, Focus, s))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foci)  #248 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def foci_from(optic: Optic, i: T.Any, s: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]:  #253 (line in Coconut source)
    """Each focus of an optic with its index, where i is the index of s."""  #254 (line in Coconut source)
    return _coconut_tail_call_of(in_order)(run_at(optic(Indexed(lambda j, x: Focus((j, x)))), i, s))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foci_from)  #253 (line in Coconut source)


def _next_or(x: T.Any, stack: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #258 (line in Coconut source)
    return stack or (x, ())  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_or)  #258 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def refill(optic: Optic, s: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #261 (line in Coconut source)
    """s with its foci replaced by xs, in order, for as many as there are."""  #262 (line in Coconut source)
    _coconut_where_stack_0 = reduce(lambda rest, x: (x, rest), list(xs)[::-1], ())  #264 (line in Coconut source)


    return _coconut_tail_call_of(evalState)(applied(optic, lambda x: state(_coconut_partial(_next_or, x)), s), _coconut_where_stack_0)  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(refill)  #261 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def onFoci(optic: Optic, choose: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]], _coconut.typing.Iterable[T.Any]], k: T.Any) -> T.Any:  #267 (line in Coconut source)
    """
    An optic that handles all the foci of another one together:
    choose(run, pairs) gets the (index, focus) pairs, and gives an action
    for each of them, in order (or for only the first few), such as
    run(index, focus), or pure(focus) to leave it alone.
    """  #273 (line in Coconut source)

    @_coconut_tco  #275 (line in Coconut source)
    def go(run: _coconut.typing.Callable[[T.Any, T.Any], T.Any], i: T.Any, s: T.Any) -> T.Any:  #275 (line in Coconut source)
        results = in_sequence(choose(run, foci_from(optic, i, s)))  #276 (line in Coconut source)
# (if nothing changed, there's no need to rebuild s, which a Fold couldn't do)
        if (isinstance)(results, Pure) and all((new is old for new, (_, old) in zip(results.val, foci_from(optic, i, s)))):  #278 (line in Coconut source)
            return _coconut_tail_call_of(pure)(s)  #279 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(refill, optic, s), results)  #280 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"_coconut": lambda: _coconut, "T": lambda: T})  #275 (line in Coconut source)


    if (isinstance)(k, Indexed):  #283 (line in Coconut source)
        return Indexed(_coconut_partial(go, k.runIndexed))  #283 (line in Coconut source)
    return _coconut_tail_call_of(plain)(lambda func, s: go(lambda _, x: func(x), (), s), k)  #284 (line in Coconut source)


#: the value of a fold with no foci
if not TYPE_CHECKING: _coconut_lazy_annotate_def(onFoci)  #267 (line in Coconut source)


nothing_seen = Const(mempty)  #289 (line in Coconut source)


__all__ = [  #292 (line in Coconut source)
    "run_identity",  #293 (line in Coconut source)
    "Foci",  #294 (line in Coconut source)
    "NoFoci",  #295 (line in Coconut source)
    "Focus",  #296 (line in Coconut source)
    "Both",  #297 (line in Coconut source)
    "Lazily",  #298 (line in Coconut source)
    "Remaining",  #299 (line in Coconut source)
    "in_order",  #300 (line in Coconut source)
    "phantom",  #301 (line in Coconut source)
    "Blank",  #302 (line in Coconut source)
    "in_sequence",  #303 (line in Coconut source)
    "Indexed",  #304 (line in Coconut source)
    "Exchange",  #305 (line in Coconut source)
    "Market",  #306 (line in Coconut source)
    "run_at",  #307 (line in Coconut source)
    "applied",  #308 (line in Coconut source)
    "plain",  #309 (line in Coconut source)
    "withIndices",  #310 (line in Coconut source)
    "together",  #311 (line in Coconut source)
    "foci",  #312 (line in Coconut source)
    "foci_from",  #313 (line in Coconut source)
    "refill",  #314 (line in Coconut source)
    "onFoci",  #315 (line in Coconut source)
    "nothing_seen"]  #316 (line in Coconut source)
