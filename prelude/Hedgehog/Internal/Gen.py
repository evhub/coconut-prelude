#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6efc7ac8

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Gen.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Gen: the generator monad, and the generators that
Hedgehog.Gen exports (with a _ before the names there that are Python's too:
Gen.list is _list here).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.enum import fromEnum  #10 (line in Coconut source)
from prelude.base.enum import maxBound  #10 (line in Coconut source)
from prelude.base.enum import minBound  #10 (line in Coconut source)
from prelude.base.enum import toEnum  #10 (line in Coconut source)
from prelude.base.foldable import sequence  #11 (line in Coconut source)
from prelude.base.foldable import toList  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import putStr  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.parsers import Liftable  #13 (line in Coconut source)
from prelude.base.parsers import lift_whole  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Monad import filterM  #16 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #17 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _to_non_empty  #17 (line in Coconut source)
from prelude.Data.Sequence import Seq  #18 (line in Coconut source)
from prelude.Hedgehog import Range as _Range  #19 (line in Coconut source)
from prelude.Hedgehog.Internal import Program as _P  #20 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as _Seed  #20 (line in Coconut source)
from prelude.Hedgehog.Internal import Shrink as _Shrink  #20 (line in Coconut source)
from prelude.Hedgehog.Internal import Tree as _Tree  #20 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Effect  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Node  #22 (line in Coconut source)
from prelude.Hedgehog.Range import Range  #23 (line in Coconut source)
from prelude.Hedgehog.Range import Size  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_GenT(_coconut.typing.Tuple['_P.Program'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('program',)  #27 (line in Coconut source)
        def __new__(cls, program: '_P.Program') -> 'GenT[_coconut.typing.Any, _coconut.typing.Any]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def program(self) -> '_P.Program':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_GenT(_coconut.typing.NamedTuple("GenT", [("program", '_P.Program')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class GenT(_coconut_data_fields_GenT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Liftable, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
    """
    newtype GenT m a = GenT {unGenT :: Size -> Seed -> TreeT (MaybeT m) a}
    -- a generator of random values, which knows how to shrink them. In a do
    --  block, a value can depend on the ones before it, but then it can only
    --  shrink after they do; values that are combined with liftA2, traverse,
    --  and the like shrink independently, which finds smaller examples.
    """  #34 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('program',)  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        program: _P.Program  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    @staticmethod  #35 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> GenT[T.Any, _coconut_typevar_B_0]:  #36 (line in Coconut source)
        return GenT(_P.Pure(x))  #36 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> GenT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #38 (line in Coconut source)
        return GenT(_mapped(func, self.program))  #38 (line in Coconut source)


    def __ap__(self, other: T.Any) -> GenT:  #40 (line in Coconut source)
        return GenT(_applied(self.program, asGenT(other).program))  #40 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], GenT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> GenT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #42 (line in Coconut source)
        return GenT(_P.Bind(self.program, func, _program_of))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __fail__(msg: str) -> GenT:  #45 (line in Coconut source)
        raise ValueError(msg)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __empty__() -> GenT:  #49 (line in Coconut source)
        return GenT(_P.Discard())  #49 (line in Coconut source)


    def __alt__(self, other: GenT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> GenT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #51 (line in Coconut source)
        return GenT(_P.OrElse(self.program, asGenT(other).program))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> GenT:  #54 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, asGenT(other))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __lift__(m: T.Any) -> GenT:  #57 (line in Coconut source)
        return GenT(_P.Lift(m))  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __liftIO__(io: T.Any) -> GenT:  #60 (line in Coconut source)
        return GenT(_P.Lift(liftIO(io)))  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __controlT__(func: T.Any) -> GenT:  #63 (line in Coconut source)
        return GenT(_P.Control(lambda run: func(_coconut_base_compose(_program_of, (run, 0, False)))))  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #66 (line in Coconut source)
        if (isinstance)(state, Node):  #66 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.value)  #66 (line in Coconut source)
        return nothing  #66 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> GenT:  #68 (line in Coconut source)
        return GenT(_hoisted(nat, self.program))  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __within__(self, example: T.Any) -> T.Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(_within)(self, example)  #70 (line in Coconut source)


    def __repr__(self) -> str:  #72 (line in Coconut source)
        return "<Gen>"  #72 (line in Coconut source)


#: type Gen = GenT Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #72 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    Gen = _coconut.TypeAliasType("Gen", 'GenT[T.Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    Gen = _coconut_type_alias('Gen', 'GenT[T.Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #76 (line in Coconut source)



@_coconut_tco  #79 (line in Coconut source)
def _within(m: T.Any, example: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    m as an action of a transformer over its monad. A do block of the
    transformer's can start with one of m's actions, so what a bind's
    function gives has to be the transformer's too.
    """  #84 (line in Coconut source)
    if (isinstance)(m.program, _P.Bind):  #87 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole(m._replace(program=m.program.m), example).__bind__)(m.program.func)  #86 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(m, example)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #79 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _hoisted(nat: _coconut.typing.Callable[[T.Any], T.Any], program: _P.Program) -> _P.Program:  #91 (line in Coconut source)
    return _coconut_tail_call_of(_P.Control)(lambda run: (bind)(nat(run(program)), (lambda step: _Tree.lower(_Tree.hoistStep(nat, step)))))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hoisted)  #91 (line in Coconut source)


class _Applied(_coconut.typing.NamedTuple("_Applied", [("steps", 'T.Tuple[T.Any, ...]')])):  #95 (line in Coconut source)
    """
    How the applicative's results are combined, without nesting (so that
    traverse can go over a long list): starting with the first value, each
    step is a function to apply to the result so far, or None to apply the
    result to the next value.
    """  #101 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('steps',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        steps: T.Tuple[T.Any, ...]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

    @_coconut_tco  #102 (line in Coconut source)
    def __call__(self, nodes: T.List[Node[T.Any]]) -> Node[T.Any]:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_Tree.zipNodes)(self.of_values, nodes)  #102 (line in Coconut source)


    def of_values(self, vals: _coconut.typing.Sequence[T.Any]) -> T.Any:  #104 (line in Coconut source)
        rest = iter(vals)  #105 (line in Coconut source)
        return reduce(lambda acc, func: acc(next(rest)) if func is None else func(acc), self.steps, next(rest))  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps',))  #106 (line in Coconut source)

if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], program: _P.Program) -> _P.Program:  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 func, program', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "program": '_P.Program', "return": '_P.Program'})  #110 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #109 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_sentinel  #111 (line in Coconut source)
                func = _coconut_sentinel  #111 (line in Coconut source)
                ms = _coconut_sentinel  #111 (line in Coconut source)
                steps = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _P.Collect):  #111 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, _P.Collect, '_P.Collect', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_1[0]  #111 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[1]  #111 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Applied):  #111 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Applied and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Applied, '_Applied', 1)  #111 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #111 (line in Coconut source)
                                _coconut_match_set_name_steps = _coconut_match_temp_3[0]  #111 (line in Coconut source)
                                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                func = _coconut_match_set_name_func  #111 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #111 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #111 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)(ms, _Applied(steps + (func,)))  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_sentinel  #112 (line in Coconut source)
                func = _coconut_sentinel  #112 (line in Coconut source)
                program = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("program" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #112 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("program")  #112 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #112 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_temp_5  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                func = _coconut_match_set_name_func  #112 (line in Coconut source)
                program = _coconut_match_set_name_program  #112 (line in Coconut source)

                return _coconut_tail_call_of(_P.Map)(program, func)  #112 (line in Coconut source)



        if _coconut_match_check_0 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped:', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _applied(func: _P.Program, arg: _P.Program) -> _P.Program:  #115 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 func, arg', {"func": '_P.Program', "arg": '_P.Program', "return": '_P.Program'})  #116 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #115 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #117 (line in Coconut source)
                ms = _coconut_sentinel  #117 (line in Coconut source)
                steps = _coconut_sentinel  #117 (line in Coconut source)
                arg = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _P.Collect):  #117 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, _P.Collect, '_P.Collect', 2)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_7  #117 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_8[0]  #117 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[1]  #117 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, _Applied):  #117 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Applied and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, _Applied, '_Applied', 1)  #117 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #117 (line in Coconut source)
                                _coconut_match_set_name_steps = _coconut_match_temp_10[0]  #117 (line in Coconut source)
                                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #117 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #117 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #117 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)((*ms, arg), _Applied(steps + (None,)))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #118 (line in Coconut source)
                func = _coconut_sentinel  #118 (line in Coconut source)
                arg = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #118 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #118 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #118 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_12  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                func = _coconut_match_set_name_func  #118 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #118 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)((func, arg), _Applied((None,)))  #118 (line in Coconut source)



        if _coconut_match_check_1 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied:', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




_nullGen: GenT = GenT(_P.Pure(None))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def asGenT(g: GenT[_coconut_typevar_M_1, _coconut_typevar_A_2]) -> GenT[_coconut_typevar_M_1, _coconut_typevar_A_2]:  #124 (line in Coconut source)
    """
    asGenT :: GenT m a -> GenT m a
    -- resolves placeholders like pure(x) and empty to GenT
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(g, _nullGen)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGenT)  #124 (line in Coconut source)


def _program_of(g: T.Any) -> _P.Program:  #132 (line in Coconut source)
    return asGenT(g).program  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program_of)  #132 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def runGenT(size: Size, seed: Seed, g: GenT[T.Any, T.Any]) -> T.Any:  #135 (line in Coconut source)
    """
    runGenT :: Size -> Seed -> GenT m a -> TreeT (MaybeT m) a
    -- an action that gives a Node, or None if the value was discarded
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.deferred)(lambda: _P.evaluate(_program_of(g), size, seed))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGenT)  #135 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    def _without_effects(step: _Tree.Step[T.Any]) -> _coconut.typing.Optional[Node[T.Any]]:  #143 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    @_coconut_match_params('1 step', {"step": '_Tree.Step[T.Any]', "return": '_coconut.typing.Optional[Node[T.Any]]'})  #143 (line in Coconut source)
    def _without_effects(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #143 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_2:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Effect):  #145 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)

                raise TypeError("this generator has effects, so it can only be used with forAllT")  #146 (line in Coconut source)

        if not _coconut_match_check_2:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_sentinel  #147 (line in Coconut source)
                node = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("node" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("node")  #147 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_15  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_2 = True  #147 (line in Coconut source)
            if _coconut_match_check_2:  #147 (line in Coconut source)
                node = _coconut_match_set_name_node  #147 (line in Coconut source)

                return node  #147 (line in Coconut source)



        if _coconut_match_check_2 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_effects:', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def evalGen(size: Size, seed: Seed, g: Gen[_coconut_typevar_A_3]) -> Maybe[Node[_coconut_typevar_A_3]]:  #150 (line in Coconut source)
    """
    evalGen :: Size -> Seed -> Gen a -> Maybe (Tree a)
    """  #153 (line in Coconut source)
    _coconut_where_node_0 = _without_effects(_P.evaluate(_program_of(g), size, seed))  #155 (line in Coconut source)


    if _coconut_where_node_0 is None:  #154 (line in Coconut source)
        return nothing  #154 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_coconut_where_node_0)  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalGen)  #150 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def toTree(g: Gen[_coconut_typevar_A_4]) -> Gen[Node[_coconut_typevar_A_4]]:  #158 (line in Coconut source)
    """
    toTree :: Gen a -> Gen (Tree a)
    -- generates a value with everything it shrinks to, which it doesn't shrink
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(generate(lambda size, seed: evalGen(size, seed, g)).__bind__)(  #163 (line in Coconut source)
        lambda found: constant(found.x) if (isinstance)(found, Just) else discard)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTree)  #158 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #168 (line in Coconut source)

def fromTree(node: Node[_coconut_typevar_A_5]) -> Gen[_coconut_typevar_A_5]:  #168 (line in Coconut source)
    """
    fromTree :: MonadGen m => Tree a -> m a
    -- always generates the root, which shrinks to the rest
    """  #172 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: node))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTree)  #168 (line in Coconut source)


def mapGenT(func: _coconut.typing.Callable[[Node[T.Any]], _coconut.typing.Optional[Node[T.Any]]], g: Gen[T.Any]) -> GenT:  #176 (line in Coconut source)
    """
    mapGenT :: (TreeT (MaybeT m) a -> TreeT (MaybeT n) b) -> GenT m a -> GenT n b
    -- changes the whole tree of values that g gives
    """  #180 (line in Coconut source)
    return GenT(_P.Over(func, _program_of(g)))  #181 (line in Coconut source)


# Combinators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapGenT)  #176 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #187 (line in Coconut source)

def generate(func: _coconut.typing.Callable[[Size, Seed], _coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #187 (line in Coconut source)
    """
    generate :: MonadGen m => (Size -> Seed -> a) -> m a
    -- a generator that doesn't shrink
    """  #191 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: Node(func(size, seed))))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #187 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def shrink(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Iterable[_coconut_typevar_A_7]], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #195 (line in Coconut source)
    """
    shrink :: MonadGen m => (a -> [a]) -> m a -> m a
    -- adds more ways to shrink g's values
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.expand, func), g)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #195 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def prune(g: Gen[_coconut_typevar_A_8]) -> Gen[_coconut_typevar_A_8]:  #203 (line in Coconut source)
    """
    prune :: MonadGen m => m a -> m a
    -- g without its shrinks
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.prune, 0), g)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prune)  #203 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[Size], Gen[_coconut_typevar_A_9]]) -> Gen[_coconut_typevar_A_9]:  #211 (line in Coconut source)
    """
    sized :: MonadGen m => (Size -> m a) -> m a
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(generate(lambda size, _: size).__bind__)(func)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #211 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #218 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[Size], Size], g: Gen[_coconut_typevar_A_10]) -> Gen[_coconut_typevar_A_10]:  #218 (line in Coconut source)
    """
    scale :: MonadGen m => (Size -> Size) -> m a -> m a
    """  #221 (line in Coconut source)
    return GenT(_P.Scale(_coconut_base_compose(func, (_check_size, 0, False)), _program_of(g)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #218 (line in Coconut source)


def _check_size(size: Size) -> Size:  #225 (line in Coconut source)
    if size < 0:  #226 (line in Coconut source)
        raise ValueError("Hedgehog.Gen.scale: negative size")  #227 (line in Coconut source)
    return size  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_size)  #225 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def resize(size: Size, g: Gen[_coconut_typevar_A_11]) -> Gen[_coconut_typevar_A_11]:  #231 (line in Coconut source)
    """
    resize :: MonadGen m => Size -> m a -> m a
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(scale)(const(size), g)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #231 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def small(g: Gen[_coconut_typevar_A_12]) -> Gen[_coconut_typevar_A_12]:  #238 (line in Coconut source)
    """
    small :: MonadGen m => m a -> m a
    -- makes the size smaller by the golden ratio, for a recursive generator
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(scale)(golden, g)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(small)  #238 (line in Coconut source)


def golden(size: Size) -> Size:  #246 (line in Coconut source)
    """
    golden :: Size -> Size
    """  #249 (line in Coconut source)
    return round(size * 0.61803398875)  #250 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(golden)  #246 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _integer_at(r: Range[T.Any], size: Size, seed: Seed) -> T.Any:  #256 (line in Coconut source)
    lo, hi = r.boundsAt(size)  #257 (line in Coconut source)
    return _coconut_tail_call_of(type(r.origin))(_Seed.nextInteger(int(lo), int(hi), seed)[0])  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer_at)  #256 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #261 (line in Coconut source)

def integral(r: Range[_coconut_typevar_A_13]) -> Gen[_coconut_typevar_A_13]:  #261 (line in Coconut source)
    """
    integral :: (MonadGen m, Integral a) => Range a -> m a
    -- an integer of the same type as the range's, which shrinks towards its
    --  origin with a binary search
    """  #266 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: _integral_node(r.origin, _integer_at(r, size, seed))))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral)  #261 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _integral_node(origin: T.Any, x: T.Any) -> Node[T.Any]:  #270 (line in Coconut source)
    if x == origin:  #271 (line in Coconut source)
        return _coconut_tail_call_of(Node)(x)  #271 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.consChild)(origin, _search_node(origin, x))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral_node)  #270 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _search_node(bottom: T.Any, top: T.Any) -> Node[T.Any]:  #274 (line in Coconut source)
    """The node for top, where it's known that there's no need to try bottom."""  #275 (line in Coconut source)
    return _coconut_tail_call_of(Node)(top, _coconut_partial(_search_shrinks, bottom, top))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_node)  #274 (line in Coconut source)


def _search_shrinks(bottom: T.Any, top: T.Any) -> _coconut.typing.Iterable[_Tree.Tree[T.Any]]:  #279 (line in Coconut source)
    _coconut_where_shrinks_0 = list(_Shrink.towards(bottom, top))  #281 (line in Coconut source)


    return map(lambda b, t: _coconut_partial(_search_node, b, t), _coconut_where_shrinks_0, _coconut_where_shrinks_0[1:])  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_shrinks)  #279 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def integral_(r: Range[_coconut_typevar_A_14]) -> Gen[_coconut_typevar_A_14]:  #284 (line in Coconut source)
    """
    integral_ :: (MonadGen m, Integral a) => Range a -> m a
    -- one that doesn't shrink
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(generate)(_coconut_partial(_integer_at, r))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral_)  #284 (line in Coconut source)


def _double_at(r: Range[float], size: Size, seed: Seed) -> float:  #292 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = r.boundsAt(size)  #294 (line in Coconut source)


    return _Seed.nextDouble(float(_coconut_where_lo_0), float(_coconut_where_hi_0), seed)[0]  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_double_at)  #292 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def realFrac_(r: Range[float]) -> Gen[float]:  #297 (line in Coconut source)
    """
    realFrac_ :: (MonadGen m, RealFrac a) => Range a -> m a
    -- one that doesn't shrink
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(generate)(_coconut_partial(_double_at, r))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFrac_)  #297 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def realFloat(r: Range[float]) -> Gen[float]:  #305 (line in Coconut source)
    """
    realFloat :: (MonadGen m, RealFloat a) => Range a -> m a
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(shrink)(_coconut_partial(_Shrink.towardsFloat, r.origin), realFrac_(r))  #309 (line in Coconut source)


# Enumerations and characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFloat)  #305 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def enum(lo: _coconut_typevar_A_15, hi: _coconut_typevar_A_15) -> Gen[_coconut_typevar_A_15]:  #315 (line in Coconut source)
    """
    enum :: (MonadGen m, Enum a) => a -> a -> m a
    -- anything from lo to hi, shrinking towards lo
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda n: toEnum(n, type(lo)), integral(_Range.constant(fromEnum(lo), fromEnum(hi))))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #315 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def enumBounded(tp: TypeForm[_coconut_typevar_A_16]) -> Gen[_coconut_typevar_A_16]:  #323 (line in Coconut source)
    """
    enumBounded :: (MonadGen m, Enum a, Bounded a) => m a
    -- any value of the type tp
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(enum)(minBound(tp), maxBound(tp))  #328 (line in Coconut source)


#: bool :: MonadGen m => m Bool
#: -- shrinks to False
if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumBounded)  #323 (line in Coconut source)


_bool: Gen[bool] = enum(False, True)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)

#: bool_ :: MonadGen m => m Bool
#: -- doesn't shrink
bool_: Gen[bool] = generate(lambda _, seed: _Seed.nextInteger(0, 1, seed)[0] != 0)  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)

#: binit :: MonadGen m => m Char
binit: Gen[str] = enum("0", "1")  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)

#: octit :: MonadGen m => m Char
octit: Gen[str] = enum("0", "7")  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)

#: digit :: MonadGen m => m Char
digit: Gen[str] = enum("0", "9")  #346 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #346 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #349 (line in Coconut source)

def constant(x: _coconut_typevar_A_17) -> Gen[_coconut_typevar_A_17]:  #349 (line in Coconut source)
    """
    constant :: MonadGen m => a -> m a
    """  #352 (line in Coconut source)
    return GenT(_P.Pure(x))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #349 (line in Coconut source)


def _nonempty(name: str, xs: T.Any) -> T.List[T.Any]:  #356 (line in Coconut source)
    items = list(toList(xs))  #357 (line in Coconut source)
    if not items:  #358 (line in Coconut source)
        raise ValueError(f"Hedgehog.Gen.{name}: used with an empty list")  #359 (line in Coconut source)
    return items  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #356 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def element(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> Gen[_coconut_typevar_A_18]:  #363 (line in Coconut source)
    """
    element :: (Foldable f, MonadGen m) => f a -> m a
    -- one of xs, shrinking towards the first
    """  #367 (line in Coconut source)
    _coconut_where_items_0 = _nonempty("element", xs)  #369 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_0), integral(_Range.constant(0, len(_coconut_where_items_0) - 1)))  #368 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #363 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def element_(xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> Gen[_coconut_typevar_A_19]:  #372 (line in Coconut source)
    """
    element_ :: MonadGen m => [a] -> m a
    -- one that doesn't shrink
    """  #376 (line in Coconut source)
    _coconut_where_items_1 = _nonempty("element_", xs)  #378 (line in Coconut source)


#: hexit :: MonadGen m => m Char
    return _coconut_tail_call_of((fmap))(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_1), integral_(_Range.constant(0, len(_coconut_where_items_1) - 1)))  #377 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(element_)  #372 (line in Coconut source)


hexit: Gen[str] = element("0123456789aAbBcCdDeEfF")  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)

#: lower :: MonadGen m => m Char
lower: Gen[str] = enum("a", "z")  #385 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #385 (line in Coconut source)

#: upper :: MonadGen m => m Char
upper: Gen[str] = enum("A", "Z")  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)

_letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"  #390 (line in Coconut source)

#: alpha :: MonadGen m => m Char
alpha: Gen[str] = element(_letters)  #393 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #393 (line in Coconut source)

#: alphaNum :: MonadGen m => m Char
alphaNum: Gen[str] = element(_letters + "0123456789")  #396 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #396 (line in Coconut source)

#: ascii :: MonadGen m => m Char
ascii: Gen[str] = enum("\0", "\x7f")  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)

#: latin1 :: MonadGen m => m Char
latin1: Gen[str] = enum("\0", "\xff")  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)


# Choices:


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def choice(gens: _coconut.typing.Iterable[Gen[_coconut_typevar_A_20]]) -> Gen[_coconut_typevar_A_20]:  #408 (line in Coconut source)
    """
    choice :: MonadGen m => [m a] -> m a
    -- one of the generators, shrinking towards the first
    """  #412 (line in Coconut source)
    _coconut_where_items_2 = _nonempty("choice", gens)  #414 (line in Coconut source)


    return _coconut_tail_call_of(integral(_Range.constant(0, len(_coconut_where_items_2) - 1)).__bind__)(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_2))  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #408 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_21]])]) -> Gen[_coconut_typevar_A_21]:  #417 (line in Coconut source)
    """
    frequency :: MonadGen m => [(Int, m a)] -> m a
    -- one of the generators, in proportion to their weights, shrinking
    --  towards the first
    """  #422 (line in Coconut source)
    _coconut_where_items_3 = _nonempty("frequency", weighted)  #426 (line in Coconut source)
    _coconut_where_totals_0 = (list)(scan((_coconut.operator.add), [w for w, _ in _coconut_where_items_3]))  #427 (line in Coconut source)


    return _coconut_tail_call_of(shrink(lambda n: (takewhile)(_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ()), _coconut_where_totals_0), integral_(_Range.constant(1, _coconut_where_totals_0[-1]))).__bind__)(  #423 (line in Coconut source)
        lambda n: next((g for total, (_w, g) in zip(_coconut_where_totals_0, _coconut_where_items_3) if n <= total)))  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #417 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #430 (line in Coconut source)

@_coconut_tco  #430 (line in Coconut source)
def recursive(  #430 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.List[Gen[_coconut_typevar_A_22]]], Gen[_coconut_typevar_A_22]], nonrecursive: _coconut.typing.Iterable[Gen[_coconut_typevar_A_22]], recursive_gens: _coconut.typing.Callable[[], _coconut.typing.Iterable[Gen[_coconut_typevar_A_22]]]  #431 (line in Coconut source)
    ) -> Gen[_coconut_typevar_A_22]:  #432 (line in Coconut source)
    """
    recursive :: MonadGen m => ([m a] -> m a) -> [m a] -> [m a] -> m a
    -- combines the generators (with choice, for example), using the
    --  recursive ones only while the size is more than 1, and halving it
    --  for them. Python is strict, so those come from a function, which can
    --  mention the generator that's being defined.
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: combine(  #440 (line in Coconut source)
        list(nonrecursive) + ([] if size <= 1 else [small(g) for g in recursive_gens()])))  #441 (line in Coconut source)


#: unicode :: MonadGen m => m Char
#: -- any character but the surrogates and the last two of the first 65536
if not TYPE_CHECKING: _coconut_lazy_annotate_def(recursive)  #430 (line in Coconut source)


unicode: Gen[str] = frequency([  #447 (line in Coconut source)
    (55296, enum("\0", "\ud7ff")),  #448 (line in Coconut source)
    (8190, enum("\ue000", "\ufffd")),  #449 (line in Coconut source)
    (1048576, enum("\U00010000", "\U0010ffff"))])  #450 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #447 (line in Coconut source)

#: unicodeAll :: MonadGen m => m Char
#: -- any character, even those that aren't allowed in text
unicodeAll: Gen[str] = enumBounded(str)  #455 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #455 (line in Coconut source)


# Conditions:


#: discard :: MonadGen m => m a
discard: Gen[T.Any] = GenT(_P.Discard())  #462 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #462 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #465 (line in Coconut source)

@_coconut_tco  #465 (line in Coconut source)
def ensure(pred: _coconut.typing.Callable[[_coconut_typevar_A_23], bool], g: Gen[_coconut_typevar_A_23]) -> Gen[_coconut_typevar_A_23]:  #465 (line in Coconut source)
    """
    ensure :: MonadGen m => (a -> Bool) -> m a -> m a
    -- discards what pred is False for (_filter tries again instead)
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(asGenT(g).__bind__)(lambda x: constant(x) if pred(x) else discard)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensure)  #465 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def _filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_24], bool], g: Gen[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #473 (line in Coconut source)
    """
    filter :: (MonadGen m, GenBase m ~ Identity) => (a -> Bool) -> m a -> m a
    -- generates bigger values, up to 100 times, until pred is True for one
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(lambda x: Just(x) if pred(x) else nothing, g)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filter)  #473 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #481 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_25], Maybe[_coconut_typevar_B_4]], g: Gen[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_B_4]:  #481 (line in Coconut source)
    """
    mapMaybe :: (MonadGen m, GenBase m ~ Identity) => (a -> Maybe b) -> m a -> m b
    -- filter and fmap in one
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(_retry)(func, asGenT(g), 0)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #481 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def _retry(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], g: Gen[T.Any], tries: int) -> Gen[T.Any]:  #489 (line in Coconut source)
    if TYPE_CHECKING:  #490 (line in Coconut source)
        _coconut_lambda_0 = (  #492 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #491 (line in Coconut source)
                mapGenT(_coconut_partial(_Tree.mapMaybe, func), frozen) if (isinstance)(func(x), Just) else _retry(func, g, tries + 1))) for  #492 (line in Coconut source)
            [x, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #491 (line in Coconut source)
    else:  #490 (line in Coconut source)
        @_coconut_tco  #490 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #490 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)
            _coconut_match_check_3 = False  #490 (line in Coconut source)
            if TYPE_CHECKING:  #490 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #490 (line in Coconut source)
                _coconut_match_set_name_frozen = _coconut_sentinel  #490 (line in Coconut source)
                x = _coconut_sentinel  #490 (line in Coconut source)
                frozen = _coconut_sentinel  #490 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #492 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
            if _coconut_match_args_len == 1:  #490 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #490 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #490 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #490 (line in Coconut source)
                    _coconut_match_set_name_frozen = _coconut_match_temp_16[1]  #490 (line in Coconut source)
                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                        _coconut_match_check_3 = True  #490 (line in Coconut source)
            if _coconut_match_check_3:  #490 (line in Coconut source)
                x = _coconut_match_set_name_x  #490 (line in Coconut source)
                frozen = _coconut_match_set_name_frozen  #490 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #490 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, frozen)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #490 (line in Coconut source)
            if _coconut_match_check_3 is False:  #490 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, frozen)) => (', _coconut_match_args, _coconut_match_kwargs)  #490 (line in Coconut source)
            if (isinstance)(func(x), Just):  #492 (line in Coconut source)
                return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.mapMaybe, func), frozen)  #492 (line in Coconut source)
            return _coconut_tail_call_of(_retry)(func, g, tries + 1)  #492 (line in Coconut source)

    if tries > 100:  #490 (line in Coconut source)
        return discard  #490 (line in Coconut source)
    return _coconut_tail_call_of(freeze(scale((_coconut_complex_partial(_coconut.operator.add, {1: 2 * tries}, 2, ())), g)).__bind__)(  #490 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #491 (line in Coconut source)
            mapGenT(_coconut_partial(_Tree.mapMaybe, func), frozen) if (isinstance)(func(x), Just) else _retry(func, g, tries + 1))) for  #492 (line in Coconut source)
        [x, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retry)  #489 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #497 (line in Coconut source)

@_coconut_tco  #497 (line in Coconut source)
def just(g: Gen[Maybe[_coconut_typevar_A_26]]) -> Gen[_coconut_typevar_A_26]:  #497 (line in Coconut source)
    """
    just :: (MonadGen m, GenBase m ~ Identity) => m (Maybe a) -> m a
    -- tries again until g gives a Just
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, g)  #502 (line in Coconut source)


# Collections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(just)  #497 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #508 (line in Coconut source)

@_coconut_tco  #508 (line in Coconut source)
def maybe(g: Gen[_coconut_typevar_A_27]) -> Gen[Maybe[_coconut_typevar_A_27]]:  #508 (line in Coconut source)
    """
    maybe :: MonadGen m => m a -> m (Maybe a)
    -- mostly Justs, more so as the size grows
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: frequency([(2, constant(nothing)), (1 + size, asGenT(g).__fmap__(Just))]))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe)  #508 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #516 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #516 (line in Coconut source)
def either(g1: Gen[_coconut_typevar_A_28], g2: Gen[_coconut_typevar_B_5]) -> Gen[Either[_coconut_typevar_A_28, _coconut_typevar_B_5]]:  #516 (line in Coconut source)
    """
    either :: MonadGen m => m a -> m b -> m (Either a b)
    -- mostly Rights, more so as the size grows
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: frequency([(2, asGenT(g1).__fmap__(Left)), (1 + size, asGenT(g2).__fmap__(Right))]))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #516 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #524 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #524 (line in Coconut source)

@_coconut_tco  #524 (line in Coconut source)
def either_(g1: Gen[_coconut_typevar_A_29], g2: Gen[_coconut_typevar_B_6]) -> Gen[Either[_coconut_typevar_A_29, _coconut_typevar_B_6]]:  #524 (line in Coconut source)
    """
    either_ :: MonadGen m => m a -> m b -> m (Either a b)
    -- as many of each
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(choice)([asGenT(g1).__fmap__(Left), asGenT(g2).__fmap__(Right)])  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either_)  #524 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #532 (line in Coconut source)

@_coconut_tco  #532 (line in Coconut source)
def _list(r: Range[int], g: Gen[_coconut_typevar_A_30]) -> Gen[T.List[_coconut_typevar_A_30]]:  #532 (line in Coconut source)
    """
    list :: MonadGen m => Range Int -> m a -> m [a]
    -- shrinks by leaving out elements as well as by shrinking them
    """  #536 (line in Coconut source)
    program = _program_of(g)  #537 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: ensure(  #538 (line in Coconut source)
        (lambda xs: len(xs) >= _Range.lowerBound(size, r)),  #539 (line in Coconut source)
        integral_(r).__bind__(lambda n: GenT(_P.Collect((program,) * n, _Tree.interleave)))))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #532 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def string(r: Range[int], g: Gen[str]) -> Gen[str]:  #544 (line in Coconut source)
    """
    string :: MonadGen m => Range Int -> m Char -> m String
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(fmap)("".join, _list(r, g))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #544 (line in Coconut source)


text = string  #551 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def utf8(r: Range[int], g: Gen[str]) -> Gen[bytes]:  #554 (line in Coconut source)
    """
    utf8 :: MonadGen m => Range Int -> m Char -> m ByteString
    -- text, encoded as UTF-8
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), string(r, g))  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8)  #554 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def _bytes(r: Range[int]) -> Gen[bytes]:  #562 (line in Coconut source)
    """
    bytes :: MonadGen m => Range Int -> m ByteString
    -- half of the time, only lowercase letters
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(bytes, choice([  #567 (line in Coconut source)
        _list(r, integral(_Range.constant(ord("a"), ord("z")))), _list(r, integral(_Range.constant(0, 255)))]))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #562 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #572 (line in Coconut source)

@_coconut_tco  #572 (line in Coconut source)
def seq(r: Range[int], g: Gen[_coconut_typevar_A_31]) -> Gen[Seq[_coconut_typevar_A_31]]:  #572 (line in Coconut source)
    """
    seq :: MonadGen m => Range Int -> m a -> m (Seq a)
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda xs: Seq(*xs), _list(r, g))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #572 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #579 (line in Coconut source)

@_coconut_tco  #579 (line in Coconut source)
def nonEmpty(r: Range[int], g: Gen[_coconut_typevar_A_32]) -> Gen[NonEmpty[_coconut_typevar_A_32]]:  #579 (line in Coconut source)
    """
    nonEmpty :: MonadGen m => Range Int -> m a -> m (NonEmpty a)
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(_list(r.__fmap__(_coconut_partial(max, 1)), g).__fmap__)(_to_non_empty)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #579 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #586 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #586 (line in Coconut source)

@_coconut_tco  #586 (line in Coconut source)
def _map(r: Range[int], g: Gen[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])]) -> Gen[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #586 (line in Coconut source)
    """
    map :: (MonadGen m, Ord k) => Range Int -> m (k, v) -> m (Map k v)
    -- as many keys as the range says, all different
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: ensure(  #591 (line in Coconut source)
        (lambda m: len(m) >= _Range.lowerBound(size, r)),  #592 (line in Coconut source)
        shrink(_Shrink.list_, integral_(r).__bind__(lambda n: _unique_by_key(n, asGenT(g), {}, 0)))  #593 (line in Coconut source)
        .__bind__(_sequence).__fmap__(frozendict)))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #586 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def _unique_by_key(n: int, g: Gen[T.Any], found: T.Any, tries: int) -> Gen[T.List[Gen[T.Any]]]:  #598 (line in Coconut source)
    """Generators for n items with different keys, each already run (so all they do is shrink)."""  #599 (line in Coconut source)
    if len(found) >= n:  #600 (line in Coconut source)
        return _coconut_tail_call_of(constant)(list(found.values())[:n])  #600 (line in Coconut source)
    if tries > 100:  #600 (line in Coconut source)
        return discard  #600 (line in Coconut source)
    return _coconut_tail_call_of(_sequence([freeze(g),] * n).__bind__)(lambda items: _unique_by_key(  #601 (line in Coconut source)
            n, g, reduce(lambda acc, item: _with_item(acc, *item), items, found), tries + 1))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_by_key)  #598 (line in Coconut source)


def _with_item(found: T.Any, item: (_coconut.typing.Tuple[T.Any, T.Any]), frozen: Gen[T.Any]) -> T.Any:  #607 (line in Coconut source)
    return found if item[0] in found else {**found, item[0]: frozen}  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_item)  #607 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def _sequence(gens: _coconut.typing.Iterable[Gen[T.Any]]) -> Gen[T.Any]:  #611 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(sequence(list(gens)), _nullGen)  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #611 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #614 (line in Coconut source)

@_coconut_tco  #614 (line in Coconut source)
def _set(r: Range[int], g: Gen[_coconut_typevar_A_33]) -> Gen[frozenset[_coconut_typevar_A_33]]:  #614 (line in Coconut source)
    """
    set :: (MonadGen m, Ord a) => Range Int -> m a -> m (Set a)
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(frozenset, _map(r, fmap(lambda x: (x, ()), asGenT(g))))  #618 (line in Coconut source)


# Subterms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #614 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #624 (line in Coconut source)

@_coconut_tco  #624 (line in Coconut source)
def freeze(g: Gen[_coconut_typevar_A_34]) -> Gen[(_coconut.typing.Tuple[_coconut_typevar_A_34, Gen[_coconut_typevar_A_34]])]:  #624 (line in Coconut source)
    """
    freeze :: MonadGen m => m a -> m (a, m a)
    -- generates a value once, without its shrinks, along with a generator
    --  that always gives it, and does have them
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(lambda node: Node((node.value, GenT(_P.of_step(node)))), g)  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #624 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #633 (line in Coconut source)

@_coconut_tco  #633 (line in Coconut source)
def subtermList(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_35]], func: _coconut.typing.Callable[[T.List[_coconut_typevar_A_35]], Gen[_coconut_typevar_A_35]]) -> Gen[_coconut_typevar_A_35]:  #633 (line in Coconut source)
    """
    subtermMVec :: MonadGen m => Vec n (m a) -> (Vec n a -> m a) -> m a
    -- what func gives for a value from each generator, which can shrink to
    --  any one of those values
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of(shrink(_one_subterm, _sequence((freeze(g).__fmap__(_coconut.operator.itemgetter((1))) for g in gens))).__bind__)(  #639 (line in Coconut source)
        lambda found: found if (isinstance)(found, GenT) else _sequence(found).__bind__(func))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermList)  #633 (line in Coconut source)


if TYPE_CHECKING:  #644 (line in Coconut source)
    def _one_subterm(found: T.Any) -> _coconut.typing.Iterable[T.Any]:  #644 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #644 (line in Coconut source)
else:  #644 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #644 (line in Coconut source)
    def _one_subterm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #644 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #644 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #644 (line in Coconut source)

        if TYPE_CHECKING:  #644 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #644 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #644 (line in Coconut source)
        if not _coconut_match_check_4:  #646 (line in Coconut source)
            if _coconut_match_args_len == 1:  #646 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], GenT):  #646 (line in Coconut source)
                    if not _coconut_match_kwargs:  #646 (line in Coconut source)
                        _coconut_match_check_4 = True  #646 (line in Coconut source)
            if _coconut_match_check_4:  #646 (line in Coconut source)

                return []  #646 (line in Coconut source)

        if not _coconut_match_check_4:  #647 (line in Coconut source)
            if TYPE_CHECKING:  #647 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #647 (line in Coconut source)
                _coconut_match_set_name_gens = _coconut_sentinel  #647 (line in Coconut source)
                gens = _coconut_sentinel  #647 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("gens" in _coconut_match_kwargs)):  #647 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gens")  #647 (line in Coconut source)
                _coconut_match_set_name_gens = _coconut_match_temp_17  #647 (line in Coconut source)
                if not _coconut_match_kwargs:  #647 (line in Coconut source)
                    _coconut_match_check_4 = True  #647 (line in Coconut source)
            if _coconut_match_check_4:  #647 (line in Coconut source)
                gens = _coconut_match_set_name_gens  #647 (line in Coconut source)

                return gens  #647 (line in Coconut source)



        if _coconut_match_check_4 is False:  #644 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one_subterm:', _coconut_match_args, _coconut_match_kwargs)  #644 (line in Coconut source)




_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #650 (line in Coconut source)

@_coconut_tco  #650 (line in Coconut source)
def subtermM(g: Gen[_coconut_typevar_A_36], func: _coconut.typing.Callable[[_coconut_typevar_A_36], Gen[_coconut_typevar_A_36]]) -> Gen[_coconut_typevar_A_36]:  #650 (line in Coconut source)
    """
    subtermM :: MonadGen m => m a -> (a -> m a) -> m a
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g,], lambda xs: func(*xs))  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM)  #650 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #657 (line in Coconut source)

@_coconut_tco  #657 (line in Coconut source)
def subterm(g: Gen[_coconut_typevar_A_37], func: _coconut.typing.Callable[[_coconut_typevar_A_37], _coconut_typevar_A_37]) -> Gen[_coconut_typevar_A_37]:  #657 (line in Coconut source)
    """
    subterm :: MonadGen m => m a -> (a -> a) -> m a
    -- func of what g gives, which can shrink to just that, for generating
    --  recursive data: e.g. subterm(expr, Neg)
    """  #662 (line in Coconut source)
    return _coconut_tail_call_of(subtermM)(g, _coconut_base_compose(func, (constant, 0, False)))  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm)  #657 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #666 (line in Coconut source)

@_coconut_tco  #666 (line in Coconut source)
def subtermM2(g1: Gen[_coconut_typevar_A_38], g2: Gen[_coconut_typevar_A_38], func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_A_38], Gen[_coconut_typevar_A_38]]) -> Gen[_coconut_typevar_A_38]:  #666 (line in Coconut source)
    """
    subtermM2 :: MonadGen m => m a -> m a -> (a -> a -> m a) -> m a
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g1, g2], lambda xs: func(*xs))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM2)  #666 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #673 (line in Coconut source)

@_coconut_tco  #673 (line in Coconut source)
def subterm2(g1: Gen[_coconut_typevar_A_39], g2: Gen[_coconut_typevar_A_39], func: _coconut.typing.Callable[[_coconut_typevar_A_39, _coconut_typevar_A_39], _coconut_typevar_A_39]) -> Gen[_coconut_typevar_A_39]:  #673 (line in Coconut source)
    """
    subterm2 :: MonadGen m => m a -> m a -> (a -> a -> a) -> m a
    -- e.g. subterm2(expr, expr, Add)
    """  #677 (line in Coconut source)
    return _coconut_tail_call_of(subtermM2)(g1, g2, _coconut_base_compose(func, (constant, 0, False)))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm2)  #673 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #681 (line in Coconut source)

@_coconut_tco  #681 (line in Coconut source)
def subtermM3(g1: Gen[_coconut_typevar_A_40], g2: Gen[_coconut_typevar_A_40], g3: Gen[_coconut_typevar_A_40], func: _coconut.typing.Callable[[_coconut_typevar_A_40, _coconut_typevar_A_40, _coconut_typevar_A_40], Gen[_coconut_typevar_A_40]]) -> Gen[_coconut_typevar_A_40]:  #681 (line in Coconut source)
    """
    subtermM3 :: MonadGen m => m a -> m a -> m a -> (a -> a -> a -> m a) -> m a
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g1, g2, g3], lambda xs: func(*xs))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM3)  #681 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #688 (line in Coconut source)

@_coconut_tco  #688 (line in Coconut source)
def subterm3(g1: Gen[_coconut_typevar_A_41], g2: Gen[_coconut_typevar_A_41], g3: Gen[_coconut_typevar_A_41], func: _coconut.typing.Callable[[_coconut_typevar_A_41, _coconut_typevar_A_41, _coconut_typevar_A_41], _coconut_typevar_A_41]) -> Gen[_coconut_typevar_A_41]:  #688 (line in Coconut source)
    """
    subterm3 :: MonadGen m => m a -> m a -> m a -> (a -> a -> a -> a) -> m a
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of(subtermM3)(g1, g2, g3, _coconut_base_compose(func, (constant, 0, False)))  #692 (line in Coconut source)


# Combinations of a list's elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm3)  #688 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #698 (line in Coconut source)

@_coconut_tco  #698 (line in Coconut source)
def subsequence(xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> Gen[T.List[_coconut_typevar_A_42]]:  #698 (line in Coconut source)
    """
    subsequence :: MonadGen m => [a] -> m [a]
    -- some of xs, in the same order
    """  #702 (line in Coconut source)
    return _coconut_tail_call_of(shrink)(_Shrink.list_, T.cast(T.Any, (asActionOf)(filterM(const(bool_), list(xs)), _nullGen)))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequence)  #698 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #706 (line in Coconut source)

@_coconut_tco  #706 (line in Coconut source)
def subset(xs: T.AbstractSet[_coconut_typevar_A_43]) -> Gen[frozenset[_coconut_typevar_A_43]]:  #706 (line in Coconut source)
    """
    subset :: MonadGen m => Set a -> m (Set a)
    """  #709 (line in Coconut source)
    return _coconut_tail_call_of(subsequence(toList(xs)).__fmap__)(frozenset)  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subset)  #706 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #713 (line in Coconut source)

@_coconut_tco  #713 (line in Coconut source)
def shuffle(xs: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> Gen[T.List[_coconut_typevar_A_44]]:  #713 (line in Coconut source)
    """
    shuffle :: MonadGen m => [a] -> m [a]
    -- xs in a random order, shrinking towards the one that they're in
    """  #717 (line in Coconut source)
# (as in Haskell, each choice of the next one shrinks towards the first left)
    return _coconut_tail_call_of(_shuffled)(tuple(xs), ())  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #713 (line in Coconut source)


@_coconut_tco  #722 (line in Coconut source)
def _shuffled(xs: T.Tuple[T.Any, ...], done: T.Any) -> Gen[T.List[T.Any]]:  #722 (line in Coconut source)
    if not xs:  #723 (line in Coconut source)
        return _coconut_tail_call_of(constant)((list)((reversed)((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _ != ()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != ())), (iterate)(_coconut.operator.itemgetter((1)), done)))))))  #723 (line in Coconut source)
    return _coconut_tail_call_of(integral(_Range.constant(0, len(xs) - 1)).__bind__)(lambda i: _shuffled(xs[:i] + xs[i + 1:], (xs[i], done)))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffled)  #722 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #728 (line in Coconut source)

@_coconut_tco  #728 (line in Coconut source)
def shuffleSeq(xs: Seq[_coconut_typevar_A_45]) -> Gen[Seq[_coconut_typevar_A_45]]:  #728 (line in Coconut source)
    """
    shuffleSeq :: MonadGen m => Seq a -> m (Seq a)
    """  #731 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda ys: Seq(*ys), shuffle(xs))  #732 (line in Coconut source)


# Looking at what a generator gives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffleSeq)  #728 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #738 (line in Coconut source)

@_coconut_tco  #738 (line in Coconut source)
def sample(g: Gen[_coconut_typevar_A_46]) -> IO[_coconut_typevar_A_46]:  #738 (line in Coconut source)
    """
    sample :: MonadIO m => Gen a -> m a
    -- one value, at size 30
    """  #742 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sampled(g, 100))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #738 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def _sampled(g: Gen[T.Any], tries: int) -> T.Any:  #746 (line in Coconut source)
    while True:  #746 (line in Coconut source)
        if tries <= 0:  #747 (line in Coconut source)
            raise ValueError("Hedgehog.Gen.sample: too many discards, could not generate a sample")  #748 (line in Coconut source)
        found = evalGen(30, unIO(_Seed.random), g)  #749 (line in Coconut source)
        if (isinstance)(found, Just):  #750 (line in Coconut source)
            return found.x.value  #750 (line in Coconut source)
        try:  #750 (line in Coconut source)
            _coconut_tre_check_0 = _sampled is _coconut_recursive_func_0  #750 (line in Coconut source)
        except _coconut.NameError:  #750 (line in Coconut source)
            _coconut_tre_check_0 = False  #750 (line in Coconut source)
        if _coconut_tre_check_0:  #750 (line in Coconut source)
            (g, tries,) = (g, tries - 1,)  #750 (line in Coconut source)
            continue  #750 (line in Coconut source)
        else:  #750 (line in Coconut source)
            return _coconut_tail_call_of(_sampled)(g, tries - 1)  #750 (line in Coconut source)
        return None  #746 (line in Coconut source)


_coconut_recursive_func_0 = _sampled  #746 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sampled)  #746 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def _print(g: Gen[T.Any]) -> IO[Unit]:  #753 (line in Coconut source)
    """
    print :: (MonadIO m, Show a) => Gen a -> m ()
    -- a value and what it shrinks to
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(_Seed.random.__bind__)(lambda seed: printWith(30, seed, g))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_print)  #753 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def printWith(size: Size, seed: Seed, g: Gen[T.Any]) -> IO[Unit]:  #761 (line in Coconut source)
    """
    printWith :: (MonadIO m, Show a) => Size -> Seed -> Gen a -> m ()
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(_outcome(evalGen(size, seed, g)))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printWith)  #761 (line in Coconut source)


if TYPE_CHECKING:  #768 (line in Coconut source)
    def _outcome(found: Maybe[Node[T.Any]]) -> str:  #768 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #768 (line in Coconut source)
else:  #768 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[Node[T.Any]]', "return": 'str'})  #768 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #768 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #768 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #768 (line in Coconut source)

        if TYPE_CHECKING:  #768 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #768 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #768 (line in Coconut source)
        if not _coconut_match_check_5:  #770 (line in Coconut source)
            if TYPE_CHECKING:  #770 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_sentinel  #770 (line in Coconut source)
                node = _coconut_sentinel  #770 (line in Coconut source)
            if _coconut_match_args_len == 1:  #770 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #770 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Just):  #770 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #770 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #770 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_19[0]  #770 (line in Coconut source)
                        if not _coconut_match_kwargs:  #770 (line in Coconut source)
                            _coconut_match_check_5 = True  #770 (line in Coconut source)
            if _coconut_match_check_5:  #770 (line in Coconut source)
                node = _coconut_match_set_name_node  #770 (line in Coconut source)

                return "\n".join([  #770 (line in Coconut source)
                    "=== Outcome ===", show(node.value), "=== Shrinks ===", *[show(c.value) for c in _Tree.forced(node)], ""])  #771 (line in Coconut source)

        if not _coconut_match_check_5:  #773 (line in Coconut source)
            if TYPE_CHECKING:  #773 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #773 (line in Coconut source)
            if _coconut_match_args_len == 1:  #773 (line in Coconut source)
                if not _coconut_match_kwargs:  #773 (line in Coconut source)
                    _coconut_match_check_5 = True  #773 (line in Coconut source)
            if _coconut_match_check_5:  #773 (line in Coconut source)

                return "=== Outcome ===\n<discard>\n"  #773 (line in Coconut source)



        if _coconut_match_check_5 is False:  #768 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args, _coconut_match_kwargs)  #768 (line in Coconut source)




@_coconut_tco  #776 (line in Coconut source)
def printTree(g: Gen[T.Any]) -> IO[Unit]:  #776 (line in Coconut source)
    """
    printTree :: (MonadIO m, Show a) => Gen a -> m ()
    -- a value and all the ways that it can shrink, as a tree
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(_Seed.random.__bind__)(lambda seed: printTreeWith(30, seed, g))  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTree)  #776 (line in Coconut source)


@_coconut_tco  #784 (line in Coconut source)
def printTreeWith(size: Size, seed: Seed, g: Gen[T.Any]) -> IO[Unit]:  #784 (line in Coconut source)
    """
    printTreeWith :: (MonadIO m, Show a) => Size -> Seed -> Gen a -> m ()
    """  #787 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(renderTree(size, seed, g))  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTreeWith)  #784 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def renderTree(size: Size, seed: Seed, g: Gen[T.Any]) -> str:  #791 (line in Coconut source)
    """
    renderTree :: Show a => Size -> Seed -> Gen a -> String
    """  #794 (line in Coconut source)
    _coconut_where_node_1 = evalGen(size, seed, g)  #796 (line in Coconut source)

    if (isinstance)(_coconut_where_node_1, Just):  #795 (line in Coconut source)
        return _coconut_tail_call_of(_Tree.render)(_Tree.mapNode(show, _coconut_where_node_1.x))  #795 (line in Coconut source)
    return "<discard>"  #795 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTree)  #791 (line in Coconut source)
