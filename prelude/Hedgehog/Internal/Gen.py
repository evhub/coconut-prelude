#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3ca2a35

# Compiled with Coconut version 3.4.0-post_dev31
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
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_GenT(_coconut.typing.Tuple['_P.Program'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('program',)  #26 (line in Coconut source)
        def __new__(cls, program: '_P.Program') -> 'GenT[_coconut.typing.Any, _coconut.typing.Any]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def program(self) -> '_P.Program':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_GenT(_coconut.typing.NamedTuple("GenT", [("program", '_P.Program')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class GenT(_coconut_data_fields_GenT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Liftable, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    newtype GenT m a = GenT {unGenT :: Size -> Seed -> TreeT (MaybeT m) a}
    -- a generator of random values, which knows how to shrink them. In a do
    --  block, a value can depend on the ones before it, but then it can only
    --  shrink after they do; values that are combined with liftA2, traverse,
    --  and the like shrink independently, which finds smaller examples.
    """  #33 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('program',)  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        program: _P.Program  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @staticmethod  #34 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> GenT[T.Any, _coconut_typevar_B_0]:  #35 (line in Coconut source)
        return GenT(_P.Pure(x))  #35 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> GenT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #37 (line in Coconut source)
        return GenT(_mapped(func, self.program))  #37 (line in Coconut source)


    def __ap__(self, other: T.Any) -> GenT:  #39 (line in Coconut source)
        return GenT(_applied(self.program, asGenT(other).program))  #39 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], GenT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> GenT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #41 (line in Coconut source)
        return GenT(_P.Bind(self.program, func, _program_of))  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __fail__(msg: str) -> GenT:  #44 (line in Coconut source)
        raise ValueError(msg)  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __empty__() -> GenT:  #48 (line in Coconut source)
        return GenT(_P.Discard())  #48 (line in Coconut source)


    def __alt__(self, other: GenT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> GenT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #50 (line in Coconut source)
        return GenT(_P.OrElse(self.program, asGenT(other).program))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> GenT:  #53 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, asGenT(other))  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __lift__(m: T.Any) -> GenT:  #56 (line in Coconut source)
        return GenT(_P.Lift(m))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    def __liftIO__(io: T.Any) -> GenT:  #59 (line in Coconut source)
        return GenT(_P.Lift(liftIO(io)))  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __controlT__(func: T.Any) -> GenT:  #62 (line in Coconut source)
        return GenT(_P.Control(lambda run: func(_coconut_base_compose(_program_of, (run, 0, False)))))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #65 (line in Coconut source)
        if (isinstance)(state, Node):  #65 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.value)  #65 (line in Coconut source)
        return nothing  #65 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> GenT:  #67 (line in Coconut source)
        return GenT(_hoisted(nat, self.program))  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __within__(self, example: T.Any) -> T.Any:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_within)(self, example)  #69 (line in Coconut source)


    def __repr__(self) -> str:  #71 (line in Coconut source)
        return "<Gen>"  #71 (line in Coconut source)


#: type Gen = GenT Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #71 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #75 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    Gen = _coconut.TypeAliasType("Gen", 'GenT[T.Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    Gen = _coconut_type_alias('Gen', 'GenT[T.Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #75 (line in Coconut source)



@_coconut_tco  #78 (line in Coconut source)
def _within(m: T.Any, example: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    m as an action of a transformer over its monad. A do block of the
    transformer's can start with one of m's actions, so what a bind's
    function gives has to be the transformer's too.
    """  #83 (line in Coconut source)
    if (isinstance)(m.program, _P.Bind):  #86 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole(m._replace(program=m.program.m), example).__bind__)(m.program.func)  #85 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(m, example)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #78 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _hoisted(nat: _coconut.typing.Callable[[T.Any], T.Any], program: _P.Program) -> _P.Program:  #90 (line in Coconut source)
    return _coconut_tail_call_of(_P.Control)(lambda run: (bind)(nat(run(program)), (lambda step: _Tree.lower(_Tree.hoistStep(nat, step)))))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hoisted)  #90 (line in Coconut source)


class _Applied(_coconut.typing.NamedTuple("_Applied", [("steps", 'T.Tuple[T.Any, ...]')])):  #94 (line in Coconut source)
    """
    How the applicative's results are combined, without nesting (so that
    traverse can go over a long list): starting with the first value, each
    step is a function to apply to the result so far, or None to apply the
    result to the next value.
    """  #100 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('steps',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        steps: T.Tuple[T.Any, ...]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)

    @_coconut_tco  #101 (line in Coconut source)
    def __call__(self, nodes: T.List[Node[T.Any]]) -> Node[T.Any]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_Tree.zipNodes)(self.of_values, nodes)  #101 (line in Coconut source)


    def of_values(self, vals: _coconut.typing.Sequence[T.Any]) -> T.Any:  #103 (line in Coconut source)
        rest = iter(vals)  #104 (line in Coconut source)
        return reduce(lambda acc, func: acc(next(rest)) if func is None else func(acc), self.steps, next(rest))  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps',))  #105 (line in Coconut source)

if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], program: _P.Program) -> _P.Program:  #108 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('0 func, program', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "program": '_P.Program', "return": '_P.Program'})  #109 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #108 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_sentinel  #110 (line in Coconut source)
                func = _coconut_sentinel  #110 (line in Coconut source)
                ms = _coconut_sentinel  #110 (line in Coconut source)
                steps = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _P.Collect):  #110 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, _P.Collect, '_P.Collect', 2)  # type: _coconut.matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_1[0]  #110 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[1]  #110 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Applied):  #110 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Applied and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Applied, '_Applied', 1)  #110 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #110 (line in Coconut source)
                                _coconut_match_set_name_steps = _coconut_match_temp_3[0]  #110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                func = _coconut_match_set_name_func  #110 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #110 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #110 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)(ms, _Applied(steps + (func,)))  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_sentinel  #111 (line in Coconut source)
                func = _coconut_sentinel  #111 (line in Coconut source)
                program = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("program" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #111 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("program")  #111 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #111 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_temp_5  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                func = _coconut_match_set_name_func  #111 (line in Coconut source)
                program = _coconut_match_set_name_program  #111 (line in Coconut source)

                return _coconut_tail_call_of(_P.Map)(program, func)  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped:', _coconut_match_args)  #108 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _applied(func: _P.Program, arg: _P.Program) -> _P.Program:  #114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('0 func, arg', {"func": '_P.Program', "arg": '_P.Program', "return": '_P.Program'})  #115 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #114 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #116 (line in Coconut source)
                ms = _coconut_sentinel  #116 (line in Coconut source)
                steps = _coconut_sentinel  #116 (line in Coconut source)
                arg = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _P.Collect):  #116 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, _P.Collect, '_P.Collect', 2)  # type: _coconut.matched_fields  #116 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_7  #116 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_8[0]  #116 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[1]  #116 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, _Applied):  #116 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Applied and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, _Applied, '_Applied', 1)  #116 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #116 (line in Coconut source)
                                _coconut_match_set_name_steps = _coconut_match_temp_10[0]  #116 (line in Coconut source)
                                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #116 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #116 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #116 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)((*ms, arg), _Applied(steps + (None,)))  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #117 (line in Coconut source)
                func = _coconut_sentinel  #117 (line in Coconut source)
                arg = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #117 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #117 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #117 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_12  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                func = _coconut_match_set_name_func  #117 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #117 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)((func, arg), _Applied((None,)))  #117 (line in Coconut source)



        if _coconut_match_check_1 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied:', _coconut_match_args)  #114 (line in Coconut source)




_nullGen: GenT = GenT(_P.Pure(None))  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def asGenT(g: GenT[_coconut_typevar_M_1, _coconut_typevar_A_2]) -> GenT[_coconut_typevar_M_1, _coconut_typevar_A_2]:  #123 (line in Coconut source)
    """
    asGenT :: GenT m a -> GenT m a
    -- resolves placeholders like pure(x) and empty to GenT
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(g, _nullGen)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGenT)  #123 (line in Coconut source)


def _program_of(g: T.Any) -> _P.Program:  #131 (line in Coconut source)
    return asGenT(g).program  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program_of)  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def runGenT(size: Size, seed: Seed, g: GenT[T.Any, T.Any]) -> T.Any:  #134 (line in Coconut source)
    """
    runGenT :: Size -> Seed -> GenT m a -> TreeT (MaybeT m) a
    -- an action that gives a Node, or None if the value was discarded
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.deferred)(lambda: _P.evaluate(_program_of(g), size, seed))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGenT)  #134 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    def _without_effects(step: _Tree.Step[T.Any]) -> _coconut.typing.Optional[Node[T.Any]]:  #142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    @_coconut_match_params('1 step', {"step": '_Tree.Step[T.Any]', "return": '_coconut.typing.Optional[Node[T.Any]]'})  #142 (line in Coconut source)
    def _without_effects(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #142 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        if not _coconut_match_check_2:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Effect):  #144 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Effect, 'Effect', 1)  # type: _coconut.matched_fields  #144 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)

                raise TypeError("this generator has effects, so it can only be used with forAllT")  #145 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_sentinel  #146 (line in Coconut source)
                node = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("node" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("node")  #146 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_15  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                node = _coconut_match_set_name_node  #146 (line in Coconut source)

                return node  #146 (line in Coconut source)



        if _coconut_match_check_2 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_effects:', _coconut_match_args)  #142 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def evalGen(size: Size, seed: Seed, g: Gen[_coconut_typevar_A_3]) -> Maybe[Node[_coconut_typevar_A_3]]:  #149 (line in Coconut source)
    """
    evalGen :: Size -> Seed -> Gen a -> Maybe (Tree a)
    """  #152 (line in Coconut source)
    _coconut_where_node_0 = _without_effects(_P.evaluate(_program_of(g), size, seed))  #154 (line in Coconut source)


    if _coconut_where_node_0 is None:  #153 (line in Coconut source)
        return nothing  #153 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_coconut_where_node_0)  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalGen)  #149 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def toTree(g: Gen[_coconut_typevar_A_4]) -> Gen[Node[_coconut_typevar_A_4]]:  #157 (line in Coconut source)
    """
    toTree :: Gen a -> Gen (Tree a)
    -- generates a value with everything it shrinks to, which it doesn't shrink
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(generate(lambda size, seed: evalGen(size, seed, g)).__bind__)(  #162 (line in Coconut source)
        lambda found: constant(found.x) if (isinstance)(found, Just) else discard)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTree)  #157 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #167 (line in Coconut source)

def fromTree(node: Node[_coconut_typevar_A_5]) -> Gen[_coconut_typevar_A_5]:  #167 (line in Coconut source)
    """
    fromTree :: MonadGen m => Tree a -> m a
    -- always generates the root, which shrinks to the rest
    """  #171 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: node))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTree)  #167 (line in Coconut source)


def mapGenT(func: _coconut.typing.Callable[[Node[T.Any]], _coconut.typing.Optional[Node[T.Any]]], g: Gen[T.Any]) -> GenT:  #175 (line in Coconut source)
    """
    mapGenT :: (TreeT (MaybeT m) a -> TreeT (MaybeT n) b) -> GenT m a -> GenT n b
    -- changes the whole tree of values that g gives
    """  #179 (line in Coconut source)
    return GenT(_P.Over(func, _program_of(g)))  #180 (line in Coconut source)


# Combinators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapGenT)  #175 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #186 (line in Coconut source)

def generate(func: _coconut.typing.Callable[[Size, Seed], _coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #186 (line in Coconut source)
    """
    generate :: MonadGen m => (Size -> Seed -> a) -> m a
    -- a generator that doesn't shrink
    """  #190 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: Node(func(size, seed))))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #186 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def shrink(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Iterable[_coconut_typevar_A_7]], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #194 (line in Coconut source)
    """
    shrink :: MonadGen m => (a -> [a]) -> m a -> m a
    -- adds more ways to shrink g's values
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.expand, func), g)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #194 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def prune(g: Gen[_coconut_typevar_A_8]) -> Gen[_coconut_typevar_A_8]:  #202 (line in Coconut source)
    """
    prune :: MonadGen m => m a -> m a
    -- g without its shrinks
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.prune, 0), g)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prune)  #202 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[Size], Gen[_coconut_typevar_A_9]]) -> Gen[_coconut_typevar_A_9]:  #210 (line in Coconut source)
    """
    sized :: MonadGen m => (Size -> m a) -> m a
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(generate(lambda size, _: size).__bind__)(func)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #210 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #217 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[Size], Size], g: Gen[_coconut_typevar_A_10]) -> Gen[_coconut_typevar_A_10]:  #217 (line in Coconut source)
    """
    scale :: MonadGen m => (Size -> Size) -> m a -> m a
    """  #220 (line in Coconut source)
    return GenT(_P.Scale(_coconut_base_compose(func, (_check_size, 0, False)), _program_of(g)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #217 (line in Coconut source)


def _check_size(size: Size) -> Size:  #224 (line in Coconut source)
    if size < 0:  #225 (line in Coconut source)
        raise ValueError("Hedgehog.Gen.scale: negative size")  #226 (line in Coconut source)
    return size  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_size)  #224 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def resize(size: Size, g: Gen[_coconut_typevar_A_11]) -> Gen[_coconut_typevar_A_11]:  #230 (line in Coconut source)
    """
    resize :: MonadGen m => Size -> m a -> m a
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(scale)(const(size), g)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #230 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def small(g: Gen[_coconut_typevar_A_12]) -> Gen[_coconut_typevar_A_12]:  #237 (line in Coconut source)
    """
    small :: MonadGen m => m a -> m a
    -- makes the size smaller by the golden ratio, for a recursive generator
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(scale)(golden, g)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(small)  #237 (line in Coconut source)


def golden(size: Size) -> Size:  #245 (line in Coconut source)
    """
    golden :: Size -> Size
    """  #248 (line in Coconut source)
    return round(size * 0.61803398875)  #249 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(golden)  #245 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _integer_at(r: Range[T.Any], size: Size, seed: Seed) -> T.Any:  #255 (line in Coconut source)
    lo, hi = r.boundsAt(size)  #256 (line in Coconut source)
    return _coconut_tail_call_of(type(r.origin))(_Seed.nextInteger(int(lo), int(hi), seed)[0])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer_at)  #255 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #260 (line in Coconut source)

def integral(r: Range[_coconut_typevar_A_13]) -> Gen[_coconut_typevar_A_13]:  #260 (line in Coconut source)
    """
    integral :: (MonadGen m, Integral a) => Range a -> m a
    -- an integer of the same type as the range's, which shrinks towards its
    --  origin with a binary search
    """  #265 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: _integral_node(r.origin, _integer_at(r, size, seed))))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral)  #260 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _integral_node(origin: T.Any, x: T.Any) -> Node[T.Any]:  #269 (line in Coconut source)
    if x == origin:  #270 (line in Coconut source)
        return _coconut_tail_call_of(Node)(x)  #270 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.consChild)(origin, _search_node(origin, x))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral_node)  #269 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _search_node(bottom: T.Any, top: T.Any) -> Node[T.Any]:  #273 (line in Coconut source)
    """The node for top, where it's known that there's no need to try bottom."""  #274 (line in Coconut source)
    return _coconut_tail_call_of(Node)(top, _coconut_partial(_search_shrinks, bottom, top))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_node)  #273 (line in Coconut source)


def _search_shrinks(bottom: T.Any, top: T.Any) -> _coconut.typing.Iterable[_Tree.Tree[T.Any]]:  #278 (line in Coconut source)
    _coconut_where_shrinks_0 = list(_Shrink.towards(bottom, top))  #280 (line in Coconut source)


    return map(lambda b, t: _coconut_partial(_search_node, b, t), _coconut_where_shrinks_0, _coconut_where_shrinks_0[1:])  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_shrinks)  #278 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def integral_(r: Range[_coconut_typevar_A_14]) -> Gen[_coconut_typevar_A_14]:  #283 (line in Coconut source)
    """
    integral_ :: (MonadGen m, Integral a) => Range a -> m a
    -- one that doesn't shrink
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(generate)(_coconut_partial(_integer_at, r))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral_)  #283 (line in Coconut source)


def _double_at(r: Range[float], size: Size, seed: Seed) -> float:  #291 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = r.boundsAt(size)  #293 (line in Coconut source)


    return _Seed.nextDouble(float(_coconut_where_lo_0), float(_coconut_where_hi_0), seed)[0]  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_double_at)  #291 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def realFrac_(r: Range[float]) -> Gen[float]:  #296 (line in Coconut source)
    """
    realFrac_ :: (MonadGen m, RealFrac a) => Range a -> m a
    -- one that doesn't shrink
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(generate)(_coconut_partial(_double_at, r))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFrac_)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def realFloat(r: Range[float]) -> Gen[float]:  #304 (line in Coconut source)
    """
    realFloat :: (MonadGen m, RealFloat a) => Range a -> m a
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(shrink)(_coconut_partial(_Shrink.towardsFloat, r.origin), realFrac_(r))  #308 (line in Coconut source)


# Enumerations and characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFloat)  #304 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def enum(lo: _coconut_typevar_A_15, hi: _coconut_typevar_A_15) -> Gen[_coconut_typevar_A_15]:  #314 (line in Coconut source)
    """
    enum :: (MonadGen m, Enum a) => a -> a -> m a
    -- anything from lo to hi, shrinking towards lo
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda n: toEnum(n, type(lo)), integral(_Range.constant(fromEnum(lo), fromEnum(hi))))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def enumBounded(tp: T.Any) -> Gen[T.Any]:  #322 (line in Coconut source)
    """
    enumBounded :: (MonadGen m, Enum a, Bounded a) => m a
    -- any value of the type tp
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(enum)(minBound(tp), maxBound(tp))  #327 (line in Coconut source)


#: bool :: MonadGen m => m Bool
#: -- shrinks to False
if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumBounded)  #322 (line in Coconut source)


_bool: Gen[bool] = enum(False, True)  #332 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #332 (line in Coconut source)

#: bool_ :: MonadGen m => m Bool
#: -- doesn't shrink
bool_: Gen[bool] = generate(lambda _, seed: _Seed.nextInteger(0, 1, seed)[0] != 0)  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)

#: binit :: MonadGen m => m Char
binit: Gen[str] = enum("0", "1")  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)

#: octit :: MonadGen m => m Char
octit: Gen[str] = enum("0", "7")  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)

#: digit :: MonadGen m => m Char
digit: Gen[str] = enum("0", "9")  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #348 (line in Coconut source)

def constant(x: _coconut_typevar_A_16) -> Gen[_coconut_typevar_A_16]:  #348 (line in Coconut source)
    """
    constant :: MonadGen m => a -> m a
    """  #351 (line in Coconut source)
    return GenT(_P.Pure(x))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #348 (line in Coconut source)


def _nonempty(name: str, xs: T.Any) -> T.List[T.Any]:  #355 (line in Coconut source)
    items = list(toList(xs))  #356 (line in Coconut source)
    if not items:  #357 (line in Coconut source)
        raise ValueError(f"Hedgehog.Gen.{name}: used with an empty list")  #358 (line in Coconut source)
    return items  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #355 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #362 (line in Coconut source)
def element(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Gen[_coconut_typevar_A_17]:  #362 (line in Coconut source)
    """
    element :: (Foldable f, MonadGen m) => f a -> m a
    -- one of xs, shrinking towards the first
    """  #366 (line in Coconut source)
    _coconut_where_items_0 = _nonempty("element", xs)  #368 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_0), integral(_Range.constant(0, len(_coconut_where_items_0) - 1)))  #367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #362 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def element_(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> Gen[_coconut_typevar_A_18]:  #371 (line in Coconut source)
    """
    element_ :: MonadGen m => [a] -> m a
    -- one that doesn't shrink
    """  #375 (line in Coconut source)
    _coconut_where_items_1 = _nonempty("element_", xs)  #377 (line in Coconut source)


#: hexit :: MonadGen m => m Char
    return _coconut_tail_call_of((fmap))(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_1), integral_(_Range.constant(0, len(_coconut_where_items_1) - 1)))  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(element_)  #371 (line in Coconut source)


hexit: Gen[str] = element("0123456789aAbBcCdDeEfF")  #381 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #381 (line in Coconut source)

#: lower :: MonadGen m => m Char
lower: Gen[str] = enum("a", "z")  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #384 (line in Coconut source)

#: upper :: MonadGen m => m Char
upper: Gen[str] = enum("A", "Z")  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)

_letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"  #389 (line in Coconut source)

#: alpha :: MonadGen m => m Char
alpha: Gen[str] = element(_letters)  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)

#: alphaNum :: MonadGen m => m Char
alphaNum: Gen[str] = element(_letters + "0123456789")  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)

#: ascii :: MonadGen m => m Char
ascii: Gen[str] = enum("\0", "\x7f")  #398 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)

#: latin1 :: MonadGen m => m Char
latin1: Gen[str] = enum("\0", "\xff")  #401 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #401 (line in Coconut source)


# Choices:


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #407 (line in Coconut source)
def choice(gens: _coconut.typing.Iterable[Gen[_coconut_typevar_A_19]]) -> Gen[_coconut_typevar_A_19]:  #407 (line in Coconut source)
    """
    choice :: MonadGen m => [m a] -> m a
    -- one of the generators, shrinking towards the first
    """  #411 (line in Coconut source)
    _coconut_where_items_2 = _nonempty("choice", gens)  #413 (line in Coconut source)


    return _coconut_tail_call_of(integral(_Range.constant(0, len(_coconut_where_items_2) - 1)).__bind__)(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_2))  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #407 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_20]])]) -> Gen[_coconut_typevar_A_20]:  #416 (line in Coconut source)
    """
    frequency :: MonadGen m => [(Int, m a)] -> m a
    -- one of the generators, in proportion to their weights, shrinking
    --  towards the first
    """  #421 (line in Coconut source)
    _coconut_where_items_3 = _nonempty("frequency", weighted)  #425 (line in Coconut source)
    _coconut_where_totals_0 = (list)(scan((_coconut.operator.add), [w for w, _ in _coconut_where_items_3]))  #426 (line in Coconut source)


    return _coconut_tail_call_of(shrink(lambda n: (takewhile)(_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ()), _coconut_where_totals_0), integral_(_Range.constant(1, _coconut_where_totals_0[-1]))).__bind__)(  #422 (line in Coconut source)
        lambda n: next((g for total, (_w, g) in zip(_coconut_where_totals_0, _coconut_where_items_3) if n <= total)))  #423 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #416 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #429 (line in Coconut source)

@_coconut_tco  #429 (line in Coconut source)
def recursive(  #429 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.List[Gen[_coconut_typevar_A_21]]], Gen[_coconut_typevar_A_21]], nonrecursive: _coconut.typing.Iterable[Gen[_coconut_typevar_A_21]], recursive_gens: _coconut.typing.Callable[[], _coconut.typing.Iterable[Gen[_coconut_typevar_A_21]]]  #430 (line in Coconut source)
    ) -> Gen[_coconut_typevar_A_21]:  #431 (line in Coconut source)
    """
    recursive :: MonadGen m => ([m a] -> m a) -> [m a] -> [m a] -> m a
    -- combines the generators (with choice, for example), using the
    --  recursive ones only while the size is more than 1, and halving it
    --  for them. Python is strict, so those come from a function, which can
    --  mention the generator that's being defined.
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: combine(  #439 (line in Coconut source)
        list(nonrecursive) + ([] if size <= 1 else [small(g) for g in recursive_gens()])))  #440 (line in Coconut source)


#: unicode :: MonadGen m => m Char
#: -- any character but the surrogates and the last two of the first 65536
if not TYPE_CHECKING: _coconut_lazy_annotate_def(recursive)  #429 (line in Coconut source)


unicode: Gen[str] = frequency([  #446 (line in Coconut source)
    (55296, enum("\0", "\ud7ff")),  #447 (line in Coconut source)
    (8190, enum("\ue000", "\ufffd")),  #448 (line in Coconut source)
    (1048576, enum("\U00010000", "\U0010ffff"))])  #449 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #446 (line in Coconut source)

#: unicodeAll :: MonadGen m => m Char
#: -- any character, even those that aren't allowed in text
unicodeAll: Gen[str] = enumBounded(str)  #454 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #454 (line in Coconut source)


# Conditions:


#: discard :: MonadGen m => m a
discard: Gen[T.Any] = GenT(_P.Discard())  #461 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #461 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def ensure(pred: _coconut.typing.Callable[[_coconut_typevar_A_22], bool], g: Gen[_coconut_typevar_A_22]) -> Gen[_coconut_typevar_A_22]:  #464 (line in Coconut source)
    """
    ensure :: MonadGen m => (a -> Bool) -> m a -> m a
    -- discards what pred is False for (_filter tries again instead)
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(asGenT(g).__bind__)(lambda x: constant(x) if pred(x) else discard)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensure)  #464 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #472 (line in Coconut source)

@_coconut_tco  #472 (line in Coconut source)
def _filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_23], bool], g: Gen[_coconut_typevar_A_23]) -> Gen[_coconut_typevar_A_23]:  #472 (line in Coconut source)
    """
    filter :: (MonadGen m, GenBase m ~ Identity) => (a -> Bool) -> m a -> m a
    -- generates bigger values, up to 100 times, until pred is True for one
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(lambda x: Just(x) if pred(x) else nothing, g)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filter)  #472 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #480 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_24], Maybe[_coconut_typevar_B_4]], g: Gen[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_B_4]:  #480 (line in Coconut source)
    """
    mapMaybe :: (MonadGen m, GenBase m ~ Identity) => (a -> Maybe b) -> m a -> m b
    -- filter and fmap in one
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(_retry)(func, asGenT(g), 0)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #480 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _retry(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], g: Gen[T.Any], tries: int) -> Gen[T.Any]:  #488 (line in Coconut source)
    if TYPE_CHECKING:  #489 (line in Coconut source)
        _coconut_lambda_0 = (  #491 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #490 (line in Coconut source)
                mapGenT(_coconut_partial(_Tree.mapMaybe, func), frozen) if (isinstance)(func(x), Just) else _retry(func, g, tries + 1))) for  #491 (line in Coconut source)
            [x, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #490 (line in Coconut source)
    else:  #489 (line in Coconut source)
        @_coconut_tco  #489 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #489 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #489 (line in Coconut source)
            _coconut_match_check_3 = False  #489 (line in Coconut source)
            if TYPE_CHECKING:  #489 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #489 (line in Coconut source)
                _coconut_match_set_name_frozen = _coconut_sentinel  #489 (line in Coconut source)
                x = _coconut_sentinel  #489 (line in Coconut source)
                frozen = _coconut_sentinel  #489 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #489 (line in Coconut source)
            if _coconut_match_args_len == 1:  #489 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #489 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #489 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #489 (line in Coconut source)
                    _coconut_match_set_name_frozen = _coconut_match_temp_16[1]  #489 (line in Coconut source)
                    if not _coconut_match_kwargs:  #489 (line in Coconut source)
                        _coconut_match_check_3 = True  #489 (line in Coconut source)
            if _coconut_match_check_3:  #489 (line in Coconut source)
                x = _coconut_match_set_name_x  #489 (line in Coconut source)
                frozen = _coconut_match_set_name_frozen  #489 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #489 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, frozen)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #489 (line in Coconut source)
            if _coconut_match_check_3 is False:  #489 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, frozen)) => (', _coconut_match_args)  #489 (line in Coconut source)
            if (isinstance)(func(x), Just):  #491 (line in Coconut source)
                return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.mapMaybe, func), frozen)  #491 (line in Coconut source)
            return _coconut_tail_call_of(_retry)(func, g, tries + 1)  #491 (line in Coconut source)

    if tries > 100:  #489 (line in Coconut source)
        return discard  #489 (line in Coconut source)
    return _coconut_tail_call_of(freeze(scale((_coconut_complex_partial(_coconut.operator.add, {1: 2 * tries}, 2, ())), g)).__bind__)(  #489 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #490 (line in Coconut source)
            mapGenT(_coconut_partial(_Tree.mapMaybe, func), frozen) if (isinstance)(func(x), Just) else _retry(func, g, tries + 1))) for  #491 (line in Coconut source)
        [x, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retry)  #488 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #496 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def just(g: Gen[Maybe[_coconut_typevar_A_25]]) -> Gen[_coconut_typevar_A_25]:  #496 (line in Coconut source)
    """
    just :: (MonadGen m, GenBase m ~ Identity) => m (Maybe a) -> m a
    -- tries again until g gives a Just
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, g)  #501 (line in Coconut source)


# Collections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(just)  #496 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #507 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def maybe(g: Gen[_coconut_typevar_A_26]) -> Gen[Maybe[_coconut_typevar_A_26]]:  #507 (line in Coconut source)
    """
    maybe :: MonadGen m => m a -> m (Maybe a)
    -- mostly Justs, more so as the size grows
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: frequency([(2, constant(nothing)), (1 + size, asGenT(g).__fmap__(Just))]))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe)  #507 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #515 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #515 (line in Coconut source)

@_coconut_tco  #515 (line in Coconut source)
def either(g1: Gen[_coconut_typevar_A_27], g2: Gen[_coconut_typevar_B_5]) -> Gen[Either[_coconut_typevar_A_27, _coconut_typevar_B_5]]:  #515 (line in Coconut source)
    """
    either :: MonadGen m => m a -> m b -> m (Either a b)
    -- mostly Rights, more so as the size grows
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: frequency([(2, asGenT(g1).__fmap__(Left)), (1 + size, asGenT(g2).__fmap__(Right))]))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #515 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #523 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def either_(g1: Gen[_coconut_typevar_A_28], g2: Gen[_coconut_typevar_B_6]) -> Gen[Either[_coconut_typevar_A_28, _coconut_typevar_B_6]]:  #523 (line in Coconut source)
    """
    either_ :: MonadGen m => m a -> m b -> m (Either a b)
    -- as many of each
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(choice)([asGenT(g1).__fmap__(Left), asGenT(g2).__fmap__(Right)])  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either_)  #523 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #531 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def _list(r: Range[int], g: Gen[_coconut_typevar_A_29]) -> Gen[T.List[_coconut_typevar_A_29]]:  #531 (line in Coconut source)
    """
    list :: MonadGen m => Range Int -> m a -> m [a]
    -- shrinks by leaving out elements as well as by shrinking them
    """  #535 (line in Coconut source)
    program = _program_of(g)  #536 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: ensure(  #537 (line in Coconut source)
        (lambda xs: len(xs) >= _Range.lowerBound(size, r)),  #538 (line in Coconut source)
        integral_(r).__bind__(lambda n: GenT(_P.Collect((program,) * n, _Tree.interleave)))))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #531 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def string(r: Range[int], g: Gen[str]) -> Gen[str]:  #543 (line in Coconut source)
    """
    string :: MonadGen m => Range Int -> m Char -> m String
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(fmap)("".join, _list(r, g))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #543 (line in Coconut source)


text = string  #550 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def utf8(r: Range[int], g: Gen[str]) -> Gen[bytes]:  #553 (line in Coconut source)
    """
    utf8 :: MonadGen m => Range Int -> m Char -> m ByteString
    -- text, encoded as UTF-8
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), string(r, g))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8)  #553 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def _bytes(r: Range[int]) -> Gen[bytes]:  #561 (line in Coconut source)
    """
    bytes :: MonadGen m => Range Int -> m ByteString
    -- half of the time, only lowercase letters
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(bytes, choice([  #566 (line in Coconut source)
        _list(r, integral(_Range.constant(ord("a"), ord("z")))), _list(r, integral(_Range.constant(0, 255)))]))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #561 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #571 (line in Coconut source)

@_coconut_tco  #571 (line in Coconut source)
def seq(r: Range[int], g: Gen[_coconut_typevar_A_30]) -> Gen[Seq[_coconut_typevar_A_30]]:  #571 (line in Coconut source)
    """
    seq :: MonadGen m => Range Int -> m a -> m (Seq a)
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda xs: Seq(*xs), _list(r, g))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #571 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def nonEmpty(r: Range[int], g: Gen[_coconut_typevar_A_31]) -> Gen[NonEmpty[_coconut_typevar_A_31]]:  #578 (line in Coconut source)
    """
    nonEmpty :: MonadGen m => Range Int -> m a -> m (NonEmpty a)
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(_list(r.__fmap__(_coconut_partial(max, 1)), g).__fmap__)(_to_non_empty)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #578 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #585 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #585 (line in Coconut source)

@_coconut_tco  #585 (line in Coconut source)
def _map(r: Range[int], g: Gen[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])]) -> Gen[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #585 (line in Coconut source)
    """
    map :: (MonadGen m, Ord k) => Range Int -> m (k, v) -> m (Map k v)
    -- as many keys as the range says, all different
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: ensure(  #590 (line in Coconut source)
        (lambda m: len(m) >= _Range.lowerBound(size, r)),  #591 (line in Coconut source)
        shrink(_Shrink.list_, integral_(r).__bind__(lambda n: _unique_by_key(n, asGenT(g), {}, 0)))  #592 (line in Coconut source)
        .__bind__(_sequence).__fmap__(frozendict)))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #585 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def _unique_by_key(n: int, g: Gen[T.Any], found: T.Any, tries: int) -> Gen[T.List[Gen[T.Any]]]:  #597 (line in Coconut source)
    """Generators for n items with different keys, each already run (so all they do is shrink)."""  #598 (line in Coconut source)
    if len(found) >= n:  #599 (line in Coconut source)
        return _coconut_tail_call_of(constant)(list(found.values())[:n])  #599 (line in Coconut source)
    if tries > 100:  #599 (line in Coconut source)
        return discard  #599 (line in Coconut source)
    return _coconut_tail_call_of(_sequence([freeze(g),] * n).__bind__)(lambda items: _unique_by_key(  #600 (line in Coconut source)
            n, g, reduce(lambda acc, item: _with_item(acc, *item), items, found), tries + 1))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_by_key)  #597 (line in Coconut source)


def _with_item(found: T.Any, item: (_coconut.typing.Tuple[T.Any, T.Any]), frozen: Gen[T.Any]) -> T.Any:  #606 (line in Coconut source)
    return found if item[0] in found else {**found, item[0]: frozen}  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_item)  #606 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _sequence(gens: _coconut.typing.Iterable[Gen[T.Any]]) -> Gen[T.Any]:  #610 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(sequence(list(gens)), _nullGen)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #610 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #613 (line in Coconut source)

@_coconut_tco  #613 (line in Coconut source)
def _set(r: Range[int], g: Gen[_coconut_typevar_A_32]) -> Gen[frozenset[_coconut_typevar_A_32]]:  #613 (line in Coconut source)
    """
    set :: (MonadGen m, Ord a) => Range Int -> m a -> m (Set a)
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(frozenset, _map(r, fmap(lambda x: (x, ()), asGenT(g))))  #617 (line in Coconut source)


# Subterms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #613 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #623 (line in Coconut source)

@_coconut_tco  #623 (line in Coconut source)
def freeze(g: Gen[_coconut_typevar_A_33]) -> Gen[(_coconut.typing.Tuple[_coconut_typevar_A_33, Gen[_coconut_typevar_A_33]])]:  #623 (line in Coconut source)
    """
    freeze :: MonadGen m => m a -> m (a, m a)
    -- generates a value once, without its shrinks, along with a generator
    --  that always gives it, and does have them
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(lambda node: Node((node.value, GenT(_P.of_step(node)))), g)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #623 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #632 (line in Coconut source)

@_coconut_tco  #632 (line in Coconut source)
def subtermList(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_34]], func: _coconut.typing.Callable[[T.List[_coconut_typevar_A_34]], Gen[_coconut_typevar_A_34]]) -> Gen[_coconut_typevar_A_34]:  #632 (line in Coconut source)
    """
    subtermMVec :: MonadGen m => Vec n (m a) -> (Vec n a -> m a) -> m a
    -- what func gives for a value from each generator, which can shrink to
    --  any one of those values
    """  #637 (line in Coconut source)
    return _coconut_tail_call_of(shrink(_one_subterm, _sequence((freeze(g).__fmap__(_coconut.operator.itemgetter((1))) for g in gens))).__bind__)(  #638 (line in Coconut source)
        lambda found: found if (isinstance)(found, GenT) else _sequence(found).__bind__(func))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermList)  #632 (line in Coconut source)


if TYPE_CHECKING:  #643 (line in Coconut source)
    def _one_subterm(found: T.Any) -> _coconut.typing.Iterable[T.Any]:  #643 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #643 (line in Coconut source)
else:  #643 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #643 (line in Coconut source)
    def _one_subterm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #643 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #643 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #643 (line in Coconut source)

        if TYPE_CHECKING:  #643 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #643 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #643 (line in Coconut source)
        if not _coconut_match_check_4:  #645 (line in Coconut source)
            if _coconut_match_args_len == 1:  #645 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], GenT):  #645 (line in Coconut source)
                    if not _coconut_match_kwargs:  #645 (line in Coconut source)
                        _coconut_match_check_4 = True  #645 (line in Coconut source)
            if _coconut_match_check_4:  #645 (line in Coconut source)

                return []  #645 (line in Coconut source)

        if not _coconut_match_check_4:  #646 (line in Coconut source)
            if TYPE_CHECKING:  #646 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #646 (line in Coconut source)
                _coconut_match_set_name_gens = _coconut_sentinel  #646 (line in Coconut source)
                gens = _coconut_sentinel  #646 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("gens" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gens")  #646 (line in Coconut source)
                _coconut_match_set_name_gens = _coconut_match_temp_17  #646 (line in Coconut source)
                if not _coconut_match_kwargs:  #646 (line in Coconut source)
                    _coconut_match_check_4 = True  #646 (line in Coconut source)
            if _coconut_match_check_4:  #646 (line in Coconut source)
                gens = _coconut_match_set_name_gens  #646 (line in Coconut source)

                return gens  #646 (line in Coconut source)



        if _coconut_match_check_4 is False:  #643 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one_subterm:', _coconut_match_args)  #643 (line in Coconut source)




_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #649 (line in Coconut source)

@_coconut_tco  #649 (line in Coconut source)
def subtermM(g: Gen[_coconut_typevar_A_35], func: _coconut.typing.Callable[[_coconut_typevar_A_35], Gen[_coconut_typevar_A_35]]) -> Gen[_coconut_typevar_A_35]:  #649 (line in Coconut source)
    """
    subtermM :: MonadGen m => m a -> (a -> m a) -> m a
    """  #652 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g,], lambda xs: func(*xs))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM)  #649 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #656 (line in Coconut source)

@_coconut_tco  #656 (line in Coconut source)
def subterm(g: Gen[_coconut_typevar_A_36], func: _coconut.typing.Callable[[_coconut_typevar_A_36], _coconut_typevar_A_36]) -> Gen[_coconut_typevar_A_36]:  #656 (line in Coconut source)
    """
    subterm :: MonadGen m => m a -> (a -> a) -> m a
    -- func of what g gives, which can shrink to just that, for generating
    --  recursive data: e.g. subterm(expr, Neg)
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(subtermM)(g, _coconut_base_compose(func, (constant, 0, False)))  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm)  #656 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #665 (line in Coconut source)

@_coconut_tco  #665 (line in Coconut source)
def subtermM2(g1: Gen[_coconut_typevar_A_37], g2: Gen[_coconut_typevar_A_37], func: _coconut.typing.Callable[[_coconut_typevar_A_37, _coconut_typevar_A_37], Gen[_coconut_typevar_A_37]]) -> Gen[_coconut_typevar_A_37]:  #665 (line in Coconut source)
    """
    subtermM2 :: MonadGen m => m a -> m a -> (a -> a -> m a) -> m a
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g1, g2], lambda xs: func(*xs))  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM2)  #665 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #672 (line in Coconut source)

@_coconut_tco  #672 (line in Coconut source)
def subterm2(g1: Gen[_coconut_typevar_A_38], g2: Gen[_coconut_typevar_A_38], func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_A_38], _coconut_typevar_A_38]) -> Gen[_coconut_typevar_A_38]:  #672 (line in Coconut source)
    """
    subterm2 :: MonadGen m => m a -> m a -> (a -> a -> a) -> m a
    -- e.g. subterm2(expr, expr, Add)
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(subtermM2)(g1, g2, _coconut_base_compose(func, (constant, 0, False)))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm2)  #672 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #680 (line in Coconut source)

@_coconut_tco  #680 (line in Coconut source)
def subtermM3(g1: Gen[_coconut_typevar_A_39], g2: Gen[_coconut_typevar_A_39], g3: Gen[_coconut_typevar_A_39], func: _coconut.typing.Callable[[_coconut_typevar_A_39, _coconut_typevar_A_39, _coconut_typevar_A_39], Gen[_coconut_typevar_A_39]]) -> Gen[_coconut_typevar_A_39]:  #680 (line in Coconut source)
    """
    subtermM3 :: MonadGen m => m a -> m a -> m a -> (a -> a -> a -> m a) -> m a
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g1, g2, g3], lambda xs: func(*xs))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM3)  #680 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #687 (line in Coconut source)

@_coconut_tco  #687 (line in Coconut source)
def subterm3(g1: Gen[_coconut_typevar_A_40], g2: Gen[_coconut_typevar_A_40], g3: Gen[_coconut_typevar_A_40], func: _coconut.typing.Callable[[_coconut_typevar_A_40, _coconut_typevar_A_40, _coconut_typevar_A_40], _coconut_typevar_A_40]) -> Gen[_coconut_typevar_A_40]:  #687 (line in Coconut source)
    """
    subterm3 :: MonadGen m => m a -> m a -> m a -> (a -> a -> a -> a) -> m a
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of(subtermM3)(g1, g2, g3, _coconut_base_compose(func, (constant, 0, False)))  #691 (line in Coconut source)


# Combinations of a list's elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm3)  #687 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #697 (line in Coconut source)

@_coconut_tco  #697 (line in Coconut source)
def subsequence(xs: _coconut.typing.Iterable[_coconut_typevar_A_41]) -> Gen[T.List[_coconut_typevar_A_41]]:  #697 (line in Coconut source)
    """
    subsequence :: MonadGen m => [a] -> m [a]
    -- some of xs, in the same order
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(shrink)(_Shrink.list_, T.cast(T.Any, (asActionOf)(filterM(const(bool_), list(xs)), _nullGen)))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequence)  #697 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #705 (line in Coconut source)

@_coconut_tco  #705 (line in Coconut source)
def subset(xs: T.AbstractSet[_coconut_typevar_A_42]) -> Gen[frozenset[_coconut_typevar_A_42]]:  #705 (line in Coconut source)
    """
    subset :: MonadGen m => Set a -> m (Set a)
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(subsequence(toList(xs)).__fmap__)(frozenset)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subset)  #705 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #712 (line in Coconut source)

@_coconut_tco  #712 (line in Coconut source)
def shuffle(xs: _coconut.typing.Iterable[_coconut_typevar_A_43]) -> Gen[T.List[_coconut_typevar_A_43]]:  #712 (line in Coconut source)
    """
    shuffle :: MonadGen m => [a] -> m [a]
    -- xs in a random order, shrinking towards the one that they're in
    """  #716 (line in Coconut source)
# (as in Haskell, each choice of the next one shrinks towards the first left)
    return _coconut_tail_call_of(_shuffled)(tuple(xs), ())  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #712 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def _shuffled(xs: T.Tuple[T.Any, ...], done: T.Any) -> Gen[T.List[T.Any]]:  #721 (line in Coconut source)
    if not xs:  #722 (line in Coconut source)
        return _coconut_tail_call_of(constant)((list)((reversed)((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _ != ()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != ())), (iterate)(_coconut.operator.itemgetter((1)), done)))))))  #722 (line in Coconut source)
    return _coconut_tail_call_of(integral(_Range.constant(0, len(xs) - 1)).__bind__)(lambda i: _shuffled(xs[:i] + xs[i + 1:], (xs[i], done)))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffled)  #721 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #727 (line in Coconut source)

@_coconut_tco  #727 (line in Coconut source)
def shuffleSeq(xs: Seq[_coconut_typevar_A_44]) -> Gen[Seq[_coconut_typevar_A_44]]:  #727 (line in Coconut source)
    """
    shuffleSeq :: MonadGen m => Seq a -> m (Seq a)
    """  #730 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda ys: Seq(*ys), shuffle(xs))  #731 (line in Coconut source)


# Looking at what a generator gives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffleSeq)  #727 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #737 (line in Coconut source)

@_coconut_tco  #737 (line in Coconut source)
def sample(g: Gen[_coconut_typevar_A_45]) -> IO[_coconut_typevar_A_45]:  #737 (line in Coconut source)
    """
    sample :: MonadIO m => Gen a -> m a
    -- one value, at size 30
    """  #741 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sampled(g, 100))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #737 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def _sampled(g: Gen[T.Any], tries: int) -> T.Any:  #745 (line in Coconut source)
    while True:  #745 (line in Coconut source)
        if tries <= 0:  #746 (line in Coconut source)
            raise ValueError("Hedgehog.Gen.sample: too many discards, could not generate a sample")  #747 (line in Coconut source)
        found = evalGen(30, unIO(_Seed.random), g)  #748 (line in Coconut source)
        if (isinstance)(found, Just):  #749 (line in Coconut source)
            return found.x.value  #749 (line in Coconut source)
        try:  #749 (line in Coconut source)
            _coconut_tre_check_0 = _sampled is _coconut_recursive_func_0  #749 (line in Coconut source)
        except _coconut.NameError:  #749 (line in Coconut source)
            _coconut_tre_check_0 = False  #749 (line in Coconut source)
        if _coconut_tre_check_0:  #749 (line in Coconut source)
            (g, tries,) = (g, tries - 1,)  #749 (line in Coconut source)
            continue  #749 (line in Coconut source)
        else:  #749 (line in Coconut source)
            return _coconut_tail_call_of(_sampled)(g, tries - 1)  #749 (line in Coconut source)
        return None  #745 (line in Coconut source)


_coconut_recursive_func_0 = _sampled  #745 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sampled)  #745 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def _print(g: Gen[T.Any]) -> IO[Unit]:  #752 (line in Coconut source)
    """
    print :: (MonadIO m, Show a) => Gen a -> m ()
    -- a value and what it shrinks to
    """  #756 (line in Coconut source)
    return _coconut_tail_call_of(_Seed.random.__bind__)(lambda seed: printWith(30, seed, g))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_print)  #752 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def printWith(size: Size, seed: Seed, g: Gen[T.Any]) -> IO[Unit]:  #760 (line in Coconut source)
    """
    printWith :: (MonadIO m, Show a) => Size -> Seed -> Gen a -> m ()
    """  #763 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(_outcome(evalGen(size, seed, g)))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printWith)  #760 (line in Coconut source)


if TYPE_CHECKING:  #767 (line in Coconut source)
    def _outcome(found: Maybe[Node[T.Any]]) -> str:  #767 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #767 (line in Coconut source)
else:  #767 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[Node[T.Any]]', "return": 'str'})  #767 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #767 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #767 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #767 (line in Coconut source)

        if TYPE_CHECKING:  #767 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #767 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #767 (line in Coconut source)
        if not _coconut_match_check_5:  #769 (line in Coconut source)
            if TYPE_CHECKING:  #769 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_sentinel  #769 (line in Coconut source)
                node = _coconut_sentinel  #769 (line in Coconut source)
            if _coconut_match_args_len == 1:  #769 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #769 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Just):  #769 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut.matched_fields  #769 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #769 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_19[0]  #769 (line in Coconut source)
                        if not _coconut_match_kwargs:  #769 (line in Coconut source)
                            _coconut_match_check_5 = True  #769 (line in Coconut source)
            if _coconut_match_check_5:  #769 (line in Coconut source)
                node = _coconut_match_set_name_node  #769 (line in Coconut source)

                return "\n".join([  #769 (line in Coconut source)
                    "=== Outcome ===", show(node.value), "=== Shrinks ===", *[show(c.value) for c in _Tree.forced(node)], ""])  #770 (line in Coconut source)

        if not _coconut_match_check_5:  #772 (line in Coconut source)
            if TYPE_CHECKING:  #772 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #772 (line in Coconut source)
            if _coconut_match_args_len == 1:  #772 (line in Coconut source)
                if not _coconut_match_kwargs:  #772 (line in Coconut source)
                    _coconut_match_check_5 = True  #772 (line in Coconut source)
            if _coconut_match_check_5:  #772 (line in Coconut source)

                return "=== Outcome ===\n<discard>\n"  #772 (line in Coconut source)



        if _coconut_match_check_5 is False:  #767 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args)  #767 (line in Coconut source)




@_coconut_tco  #775 (line in Coconut source)
def printTree(g: Gen[T.Any]) -> IO[Unit]:  #775 (line in Coconut source)
    """
    printTree :: (MonadIO m, Show a) => Gen a -> m ()
    -- a value and all the ways that it can shrink, as a tree
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(_Seed.random.__bind__)(lambda seed: printTreeWith(30, seed, g))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTree)  #775 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def printTreeWith(size: Size, seed: Seed, g: Gen[T.Any]) -> IO[Unit]:  #783 (line in Coconut source)
    """
    printTreeWith :: (MonadIO m, Show a) => Size -> Seed -> Gen a -> m ()
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(renderTree(size, seed, g))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTreeWith)  #783 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def renderTree(size: Size, seed: Seed, g: Gen[T.Any]) -> str:  #790 (line in Coconut source)
    """
    renderTree :: Show a => Size -> Seed -> Gen a -> String
    """  #793 (line in Coconut source)
    _coconut_where_node_1 = evalGen(size, seed, g)  #795 (line in Coconut source)

    if (isinstance)(_coconut_where_node_1, Just):  #794 (line in Coconut source)
        return _coconut_tail_call_of(_Tree.render)(_Tree.mapNode(show, _coconut_where_node_1.x))  #794 (line in Coconut source)
    return "<discard>"  #794 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTree)  #790 (line in Coconut source)
