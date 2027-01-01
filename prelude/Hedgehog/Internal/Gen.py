#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89f96dfa

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.enum import fromEnum  #18 (line in Coconut source)
from prelude.base.enum import maxBound  #18 (line in Coconut source)
from prelude.base.enum import minBound  #18 (line in Coconut source)
from prelude.base.enum import toEnum  #18 (line in Coconut source)
from prelude.base.foldable import sequence  #19 (line in Coconut source)
from prelude.base.foldable import toList  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import putStr  #20 (line in Coconut source)
from prelude.base.io import unIO  #20 (line in Coconut source)
from prelude.base.parsers import Liftable  #21 (line in Coconut source)
from prelude.base.parsers import lift_whole  #21 (line in Coconut source)
from prelude.base.show import show  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Control.Monad import filterM  #24 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _to_non_empty  #25 (line in Coconut source)
from prelude.Data.Sequence import Seq  #26 (line in Coconut source)
from prelude.Hedgehog import Range as _Range  #27 (line in Coconut source)
from prelude.Hedgehog.Internal import Program as _P  #28 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as _Seed  #28 (line in Coconut source)
from prelude.Hedgehog.Internal import Shrink as _Shrink  #28 (line in Coconut source)
from prelude.Hedgehog.Internal import Tree as _Tree  #28 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #34 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Effect  #35 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Node  #35 (line in Coconut source)
from prelude.Hedgehog.Range import Range  #36 (line in Coconut source)
from prelude.Hedgehog.Range import Size  #36 (line in Coconut source)
from prelude.typevars import TypeForm  #37 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #68 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_GenT(_coconut.typing.Tuple['_P.Program'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('program',)  #40 (line in Coconut source)
        def __new__(cls, program: '_P.Program') -> 'GenT[_coconut.typing.Any, _coconut.typing.Any]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def program(self) -> '_P.Program':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_GenT(_coconut.NamedTuple("GenT", [("program", '_P.Program')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class GenT(_coconut_data_fields_GenT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Liftable, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #40 (line in Coconut source)
    """
    newtype GenT m a = GenT {unGenT :: Size -> Seed -> TreeT (MaybeT m) a}
    -- a generator of random values, which knows how to shrink them. In a do
    --  block, a value can depend on the ones before it, but then it can only
    --  shrink after they do; values that are combined with liftA2, traverse,
    --  and the like shrink independently, which finds smaller examples.
    """  #47 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('program',)  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        program: _P.Program  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #40 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #40 (line in Coconut source)
        __iter_getitem__ = None  #40 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> GenT[T.Any, _coconut_typevar_B_0]:  #49 (line in Coconut source)
        return GenT(_P.Pure(x))  #49 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> GenT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #51 (line in Coconut source)
        return GenT(_mapped(func, self.program))  #51 (line in Coconut source)


    def __ap__(self, other: T.Any) -> GenT:  #53 (line in Coconut source)
        return GenT(  #53 (line in Coconut source)
            _applied(self.program, asGenT(other).program))  #54 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], GenT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> GenT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #57 (line in Coconut source)
        return GenT(  #57 (line in Coconut source)
            _P.Bind(self.program, func, _program_of))  #58 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __fail__(msg: str) -> GenT:  #62 (line in Coconut source)
        raise ValueError(msg)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __empty__() -> GenT:  #66 (line in Coconut source)
        return GenT(_P.Discard())  #66 (line in Coconut source)


    def __alt__(self, other: GenT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> GenT[_coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #68 (line in Coconut source)
        return GenT(_P.OrElse(self.program, asGenT(other).program))  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> GenT:  #71 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, asGenT(other))  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __lift__(m: T.Any) -> GenT:  #74 (line in Coconut source)
        return GenT(_P.Lift(m))  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __liftIO__(io: T.Any) -> GenT:  #77 (line in Coconut source)
        return GenT(_P.Lift(liftIO(io)))  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    def __controlT__(func: T.Any) -> GenT:  #80 (line in Coconut source)
        return GenT(  #80 (line in Coconut source)
            _P.Control(lambda run: func(_coconut_base_compose(_program_of, (run, 0, False)))))  #81 (line in Coconut source)


    @staticmethod  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #85 (line in Coconut source)
        if (isinstance)(state, Node):  #86 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.value)  #86 (line in Coconut source)
        return nothing  #86 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> GenT:  #89 (line in Coconut source)
        return GenT(_hoisted(nat, self.program))  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __within__(self, example: T.Any) -> T.Any:  #91 (line in Coconut source)
        return _coconut_tail_call_of(_within)(self, example)  #91 (line in Coconut source)


    def __repr__(self) -> str:  #93 (line in Coconut source)
        return "<Gen>"  #93 (line in Coconut source)


    #: type Gen = GenT Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #93 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #97 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    Gen = _coconut.TypeAliasType("Gen", 'GenT[T.Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    Gen = _coconut_type_alias('Gen', 'GenT[T.Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #97 (line in Coconut source)



@_coconut_tco  #100 (line in Coconut source)
def _within(m: T.Any, example: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    m as an action of a transformer over its monad. A do block of the
    transformer's can start with one of m's actions, so what a bind's
    function gives has to be the transformer's too.
    """  #105 (line in Coconut source)
    if (isinstance)(m.program, _P.Bind):  #108 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole(m._replace(program=m.program.m), example).__bind__)(m.program.func)  #107 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(m, example)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #100 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _hoisted(nat: _coconut.typing.Callable[[T.Any], T.Any], program: _P.Program) -> _P.Program:  #112 (line in Coconut source)
    return _coconut_tail_call_of(_P.Control)(  #113 (line in Coconut source)
        lambda run: (bind)(nat(run(program)), (lambda step: _Tree.lower(_Tree.hoistStep(nat, step)))))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hoisted)  #112 (line in Coconut source)


class _Applied(_coconut.NamedTuple("_Applied", [("steps", 'T.Tuple[T.Any, ...]')])):  #118 (line in Coconut source)
    """
    How the applicative's results are combined, without nesting (so that
    traverse can go over a long list): starting with the first value, each
    step is a function to apply to the result so far, or None to apply the
    result to the next value.
    """  #124 (line in Coconut source)

    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('steps',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        steps: T.Tuple[T.Any, ...]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

    @_coconut_tco  #126 (line in Coconut source)
    def __call__(self, nodes: T.List[Node[T.Any]]) -> Node[T.Any]:  #126 (line in Coconut source)
        return _coconut_tail_call_of(_Tree.zipNodes)(  #126 (line in Coconut source)
            self.of_values, nodes)  #127 (line in Coconut source)


    def of_values(self, vals: _coconut.typing.Sequence[T.Any]) -> T.Any:  #130 (line in Coconut source)
        rest = iter(vals)  #131 (line in Coconut source)
        return reduce(  #132 (line in Coconut source)
            lambda acc, func: acc(next(rest)) if func is None else func(acc),  #133 (line in Coconut source)
            self.steps,  #134 (line in Coconut source)
            next(rest))  #135 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps',))  #132 (line in Coconut source)

if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], program: _P.Program) -> _P.Program:  #139 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _P.Collect, '_P.Collect', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        if _coconut.isinstance(program, _P.Collect) and _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(_P.Collect)(program))[1]  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Applied)  #141 (line in Coconut source)
            ms = _coconut.data_fields_tuple(_coconut.fields_of(_P.Collect)(program))[0]  #141 (line in Coconut source)
            steps = _coconut_case_item_0.steps  #141 (line in Coconut source)
            return _P.Collect(  #141 (line in Coconut source)
                ms, _Applied(steps + (func,)))  #142 (line in Coconut source)
        _coconut_case_program_0 = _coconut_sentinel  #144 (line in Coconut source)
        return _P.Map(_coconut_case_program_0, func)  #144 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 func, program', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "program": '_P.Program', "return": '_P.Program'})  #139 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_0:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_0, _P.Collect):  #141 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, _P.Collect, '_P.Collect', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_1[0]  #141 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[1]  #141 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Applied):  #141 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Applied and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Applied, '_Applied', 1)  #141 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #141 (line in Coconut source)
                                _coconut_match_set_name_steps = _coconut_match_temp_3[0]  #141 (line in Coconut source)
                                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                    _coconut_match_check_0 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #141 (line in Coconut source)
                        _coconut_match_check_0 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, _P.Collect, '_P.Collect', 2, ())  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                func = _coconut_match_set_name_func  #141 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #141 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #141 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)(  #141 (line in Coconut source)
                    ms, _Applied(steps + (func,)))  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("program" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #144 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("program")  #144 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #144 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_temp_5  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                func = _coconut_match_set_name_func  #144 (line in Coconut source)
                program = _coconut_match_set_name_program  #144 (line in Coconut source)

                return _coconut_tail_call_of(_P.Map)(program, func)  #144 (line in Coconut source)



        if not _coconut_match_check_0:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #139 (line in Coconut source)




if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _applied(func: _P.Program, arg: _P.Program) -> _P.Program:  #147 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, _P.Collect, '_P.Collect', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut.isinstance(func, _P.Collect) and _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(_P.Collect)(func))[1]  #149 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Applied)  #149 (line in Coconut source)
            ms = _coconut.data_fields_tuple(_coconut.fields_of(_P.Collect)(func))[0]  #149 (line in Coconut source)
            steps = _coconut_case_item_1.steps  #149 (line in Coconut source)
            return _P.Collect(  #149 (line in Coconut source)
                (*ms, arg), _Applied(steps + (None,)))  #150 (line in Coconut source)
        _coconut_case_func_0 = _coconut_sentinel  #152 (line in Coconut source)
        return _P.Collect((_coconut_case_func_0, arg), _Applied((None,)))  #152 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('0 func, arg', {"func": '_P.Program', "arg": '_P.Program', "return": '_P.Program'})  #147 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #149 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_6, _P.Collect):  #149 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, _P.Collect, '_P.Collect', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_7  #149 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_8[0]  #149 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[1]  #149 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, _Applied):  #149 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Applied and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, _Applied, '_Applied', 1)  #149 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #149 (line in Coconut source)
                                _coconut_match_set_name_steps = _coconut_match_temp_10[0]  #149 (line in Coconut source)
                                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                    _coconut_match_check_1 = True  #149 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #149 (line in Coconut source)
                        _coconut_match_check_1 = None  #149 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, _P.Collect, '_P.Collect', 2, ())  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #149 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #149 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #149 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)(  #149 (line in Coconut source)
                    (*ms, arg), _Applied(steps + (None,)))  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #152 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #152 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #152 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_12  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                func = _coconut_match_set_name_func  #152 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #152 (line in Coconut source)

                return _coconut_tail_call_of(_P.Collect)((func, arg), _Applied((None,)))  #152 (line in Coconut source)



        if not _coconut_match_check_1:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #147 (line in Coconut source)




_nullGen: GenT = GenT(_P.Pure(None))  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def asGenT(g: GenT[_coconut_typevar_M_1, _coconut_typevar_A_2]) -> GenT[_coconut_typevar_M_1, _coconut_typevar_A_2]:  #158 (line in Coconut source)
    """
    asGenT :: GenT m a -> GenT m a
    -- resolves placeholders like pure(x) and empty to GenT
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(g, _nullGen)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGenT)  #158 (line in Coconut source)


def _program_of(g: T.Any) -> _P.Program:  #166 (line in Coconut source)
    return asGenT(g).program  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program_of)  #166 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def runGenT(size: Size, seed: Seed, g: GenT[T.Any, T.Any]) -> T.Any:  #169 (line in Coconut source)
    """
    runGenT :: Size -> Seed -> GenT m a -> TreeT (MaybeT m) a
    -- an action that gives a Node, or None if the value was discarded
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.deferred)(lambda: _P.evaluate(_program_of(g), size, seed))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGenT)  #169 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    def _without_effects(step: _Tree.Step[T.Any]) -> _coconut.typing.Optional[Node[T.Any]]:  #177 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        if _coconut.isinstance(step, Effect):  #179 (line in Coconut source)
            raise TypeError(  #180 (line in Coconut source)
                "this generator has effects, so it can only be used with forAllT")  #181 (line in Coconut source)
        node = step  #183 (line in Coconut source)
        return node  #183 (line in Coconut source)


else:  #177 (line in Coconut source)
    @_coconut_match_params('1 step', {"step": '_Tree.Step[T.Any]', "return": '_coconut.typing.Optional[Node[T.Any]]'})  #177 (line in Coconut source)
    def _without_effects(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_2:  #179 (line in Coconut source)
            if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Effect if TYPE_CHECKING or _coconut_type(Effect) is _coconut_type else _coconut_checkable(Effect)):  #179 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Effect, 'Effect', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_2 = True  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #179 (line in Coconut source)
                        _coconut_match_check_2 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Effect, 'Effect', 1, ())  #179 (line in Coconut source)
            if _coconut_match_check_2:  #179 (line in Coconut source)

                raise TypeError(  #180 (line in Coconut source)
                    "this generator has effects, so it can only be used with forAllT")  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("node" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("node")  #183 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_15  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                node = _coconut_match_set_name_node  #183 (line in Coconut source)

                return node  #183 (line in Coconut source)



        if not _coconut_match_check_2:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_effects', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #177 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def evalGen(size: Size, seed: Seed, g: Gen[_coconut_typevar_A_3]) -> Maybe[Node[_coconut_typevar_A_3]]:  #186 (line in Coconut source)
    """
    evalGen :: Size -> Seed -> Gen a -> Maybe (Tree a)
    """  #189 (line in Coconut source)
    _coconut_where_node_0 = _without_effects(_P.evaluate(_program_of(g), size, seed))  #191 (line in Coconut source)


    if _coconut_where_node_0 is None:  #190 (line in Coconut source)
        return nothing  #190 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_coconut_where_node_0)  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalGen)  #186 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def toTree(g: Gen[_coconut_typevar_A_4]) -> Gen[Node[_coconut_typevar_A_4]]:  #194 (line in Coconut source)
    """
    toTree :: Gen a -> Gen (Tree a)
    -- generates a value with everything it shrinks to, which it doesn't shrink
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(generate(lambda size, seed: evalGen(size, seed, g)).__bind__)(  #199 (line in Coconut source)
        lambda found: constant(found.x) if (isinstance)(found, Just) else discard)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTree)  #194 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #204 (line in Coconut source)

def fromTree(node: Node[_coconut_typevar_A_5]) -> Gen[_coconut_typevar_A_5]:  #204 (line in Coconut source)
    """
    fromTree :: MonadGen m => Tree a -> m a
    -- always generates the root, which shrinks to the rest
    """  #208 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: node))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTree)  #204 (line in Coconut source)


def mapGenT(func: _coconut.typing.Callable[[Node[T.Any]], _coconut.typing.Optional[Node[T.Any]]], g: Gen[T.Any]) -> GenT:  #212 (line in Coconut source)
    """
    mapGenT :: (TreeT (MaybeT m) a -> TreeT (MaybeT n) b) -> GenT m a -> GenT n b
    -- changes the whole tree of values that g gives
    """  #216 (line in Coconut source)
    return GenT(_P.Over(func, _program_of(g)))  #217 (line in Coconut source)


# Combinators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapGenT)  #212 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #223 (line in Coconut source)

def generate(func: _coconut.typing.Callable[[Size, Seed], _coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #223 (line in Coconut source)
    """
    generate :: MonadGen m => (Size -> Seed -> a) -> m a
    -- a generator that doesn't shrink
    """  #227 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: Node(func(size, seed))))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #223 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def shrink(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Iterable[_coconut_typevar_A_7]], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #231 (line in Coconut source)
    """
    shrink :: MonadGen m => (a -> [a]) -> m a -> m a
    -- adds more ways to shrink g's values
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.expand, func), g)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #231 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def prune(g: Gen[_coconut_typevar_A_8]) -> Gen[_coconut_typevar_A_8]:  #239 (line in Coconut source)
    """
    prune :: MonadGen m => m a -> m a
    -- g without its shrinks
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.prune, 0), g)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prune)  #239 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[Size], Gen[_coconut_typevar_A_9]]) -> Gen[_coconut_typevar_A_9]:  #247 (line in Coconut source)
    """
    sized :: MonadGen m => (Size -> m a) -> m a
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(generate(lambda size, _: size).__bind__)(func)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #247 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #254 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[Size], Size], g: Gen[_coconut_typevar_A_10]) -> Gen[_coconut_typevar_A_10]:  #254 (line in Coconut source)
    """
    scale :: MonadGen m => (Size -> Size) -> m a -> m a
    """  #257 (line in Coconut source)
    return GenT(_P.Scale(_coconut_base_compose(func, (_check_size, 0, False)), _program_of(g)))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #254 (line in Coconut source)


def _check_size(size: Size) -> Size:  #261 (line in Coconut source)
    if size < 0:  #262 (line in Coconut source)
        raise ValueError("Hedgehog.Gen.scale: negative size")  #263 (line in Coconut source)
    return size  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_size)  #261 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def resize(size: Size, g: Gen[_coconut_typevar_A_11]) -> Gen[_coconut_typevar_A_11]:  #267 (line in Coconut source)
    """
    resize :: MonadGen m => Size -> m a -> m a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(scale)(const(size), g)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #267 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def small(g: Gen[_coconut_typevar_A_12]) -> Gen[_coconut_typevar_A_12]:  #274 (line in Coconut source)
    """
    small :: MonadGen m => m a -> m a
    -- makes the size smaller by the golden ratio, for a recursive generator
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(scale)(golden, g)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(small)  #274 (line in Coconut source)


def golden(size: Size) -> Size:  #282 (line in Coconut source)
    """
    golden :: Size -> Size
    """  #285 (line in Coconut source)
    return round(size * 0.61803398875)  #286 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(golden)  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _integer_at(r: Range[T.Any], size: Size, seed: Seed) -> T.Any:  #292 (line in Coconut source)
    lo, hi = r.boundsAt(size)  #293 (line in Coconut source)
    return _coconut_tail_call_of(type(r.origin))(_Seed.nextInteger(int(lo), int(hi), seed)[0])  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer_at)  #292 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #297 (line in Coconut source)

def integral(r: Range[_coconut_typevar_A_13]) -> Gen[_coconut_typevar_A_13]:  #297 (line in Coconut source)
    """
    integral :: (MonadGen m, Integral a) => Range a -> m a
    -- an integer of the same type as the range's, which shrinks towards its
    --  origin with a binary search
    """  #302 (line in Coconut source)
    return GenT(_P.Draw(lambda size, seed: _integral_node(r.origin, _integer_at(r, size, seed))))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral)  #297 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _integral_node(origin: T.Any, x: T.Any) -> Node[T.Any]:  #306 (line in Coconut source)
    if x == origin:  #307 (line in Coconut source)
        return _coconut_tail_call_of(Node)(x)  #307 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.consChild)(origin, _search_node(origin, x))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral_node)  #306 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _search_node(bottom: T.Any, top: T.Any) -> Node[T.Any]:  #310 (line in Coconut source)
    """The node for top, where it's known that there's no need to try bottom."""  #311 (line in Coconut source)
    return _coconut_tail_call_of(Node)(top, _coconut_partial(_search_shrinks, bottom, top))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_node)  #310 (line in Coconut source)


def _search_shrinks(bottom: T.Any, top: T.Any) -> _coconut.typing.Iterable[_Tree.Tree[T.Any]]:  #315 (line in Coconut source)
    _coconut_where_shrinks_0 = list(_Shrink.towards(bottom, top))  #317 (line in Coconut source)


    return map(lambda b, t: _coconut_partial(_search_node, b, t), _coconut_where_shrinks_0, _coconut_where_shrinks_0[1:])  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_shrinks)  #315 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def integral_(r: Range[_coconut_typevar_A_14]) -> Gen[_coconut_typevar_A_14]:  #320 (line in Coconut source)
    """
    integral_ :: (MonadGen m, Integral a) => Range a -> m a
    -- one that doesn't shrink
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(generate)(_coconut_partial(_integer_at, r))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral_)  #320 (line in Coconut source)


def _double_at(r: Range[float], size: Size, seed: Seed) -> float:  #328 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = r.boundsAt(size)  #330 (line in Coconut source)


    return _Seed.nextDouble(float(_coconut_where_lo_0), float(_coconut_where_hi_0), seed)[0]  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_double_at)  #328 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def realFrac_(r: Range[float]) -> Gen[float]:  #333 (line in Coconut source)
    """
    realFrac_ :: (MonadGen m, RealFrac a) => Range a -> m a
    -- one that doesn't shrink
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(generate)(_coconut_partial(_double_at, r))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFrac_)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def realFloat(r: Range[float]) -> Gen[float]:  #341 (line in Coconut source)
    """
    realFloat :: (MonadGen m, RealFloat a) => Range a -> m a
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(shrink)(_coconut_partial(_Shrink.towardsFloat, r.origin), realFrac_(r))  #345 (line in Coconut source)


# Enumerations and characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFloat)  #341 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def enum(lo: _coconut_typevar_A_15, hi: _coconut_typevar_A_15) -> Gen[_coconut_typevar_A_15]:  #351 (line in Coconut source)
    """
    enum :: (MonadGen m, Enum a) => a -> a -> m a
    -- anything from lo to hi, shrinking towards lo
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #356 (line in Coconut source)
        lambda n: toEnum(n, type(lo)),  #357 (line in Coconut source)
        integral(_Range.constant(fromEnum(lo), fromEnum(hi))))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #351 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def enumBounded(tp: TypeForm[_coconut_typevar_A_16]) -> Gen[_coconut_typevar_A_16]:  #361 (line in Coconut source)
    """
    enumBounded :: (MonadGen m, Enum a, Bounded a) => m a
    -- any value of the type tp
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(enum)(minBound(tp), maxBound(tp))  #366 (line in Coconut source)


#: bool :: MonadGen m => m Bool
#: -- shrinks to False
if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumBounded)  #361 (line in Coconut source)


_bool: Gen[bool] = enum(False, True)  #371 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #371 (line in Coconut source)

#: bool_ :: MonadGen m => m Bool
#: -- doesn't shrink
bool_: Gen[bool] = generate(lambda _, seed: _Seed.nextInteger(0, 1, seed)[0] != 0)  #375 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #375 (line in Coconut source)

#: binit :: MonadGen m => m Char
binit: Gen[str] = enum("0", "1")  #378 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #378 (line in Coconut source)

#: octit :: MonadGen m => m Char
octit: Gen[str] = enum("0", "7")  #381 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #381 (line in Coconut source)

#: digit :: MonadGen m => m Char
digit: Gen[str] = enum("0", "9")  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #384 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #387 (line in Coconut source)

def constant(x: _coconut_typevar_A_17) -> Gen[_coconut_typevar_A_17]:  #387 (line in Coconut source)
    """
    constant :: MonadGen m => a -> m a
    """  #390 (line in Coconut source)
    return GenT(_P.Pure(x))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #387 (line in Coconut source)


def _nonempty(name: str, xs: T.Any) -> T.List[T.Any]:  #394 (line in Coconut source)
    items = list(toList(xs))  #395 (line in Coconut source)
    if not items:  #396 (line in Coconut source)
        raise ValueError(f"Hedgehog.Gen.{name}: used with an empty list")  #397 (line in Coconut source)
    return items  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #394 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def element(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> Gen[_coconut_typevar_A_18]:  #401 (line in Coconut source)
    """
    element :: (Foldable f, MonadGen m) => f a -> m a
    -- one of xs, shrinking towards the first
    """  #405 (line in Coconut source)
    _coconut_where_items_0 = _nonempty("element", xs)  #407 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_0), integral(_Range.constant(0, len(_coconut_where_items_0) - 1)))  #406 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #401 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #410 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def element_(xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> Gen[_coconut_typevar_A_19]:  #410 (line in Coconut source)
    """
    element_ :: MonadGen m => [a] -> m a
    -- one that doesn't shrink
    """  #414 (line in Coconut source)
    _coconut_where_items_1 = _nonempty("element_", xs)  #416 (line in Coconut source)


    #: hexit :: MonadGen m => m Char
    return _coconut_tail_call_of((fmap))(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_1), integral_(_Range.constant(0, len(_coconut_where_items_1) - 1)))  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(element_)  #410 (line in Coconut source)


hexit: Gen[str] = element("0123456789aAbBcCdDeEfF")  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)

#: lower :: MonadGen m => m Char
lower: Gen[str] = enum("a", "z")  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)

#: upper :: MonadGen m => m Char
upper: Gen[str] = enum("A", "Z")  #426 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)

_letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"  #428 (line in Coconut source)

#: alpha :: MonadGen m => m Char
alpha: Gen[str] = element(_letters)  #431 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #431 (line in Coconut source)

#: alphaNum :: MonadGen m => m Char
alphaNum: Gen[str] = element(_letters + "0123456789")  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)

#: ascii :: MonadGen m => m Char
ascii: Gen[str] = enum("\0", "\x7f")  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)

#: latin1 :: MonadGen m => m Char
latin1: Gen[str] = enum("\0", "\xff")  #440 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #440 (line in Coconut source)


# Choices:


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #450 (line in Coconut source)
def choice(gens: _coconut.typing.Iterable[Gen[_coconut_typevar_A_20]]) -> Gen[_coconut_typevar_A_20]:  #446 (line in Coconut source)
    """
    choice :: MonadGen m => [m a] -> m a
    -- one of the generators, shrinking towards the first
    """  #450 (line in Coconut source)
    _coconut_where_items_2 = _nonempty("choice", gens)  #452 (line in Coconut source)


    return _coconut_tail_call_of(integral(_Range.constant(0, len(_coconut_where_items_2) - 1)).__bind__)(_coconut_partial(_coconut.operator.getitem, _coconut_where_items_2))  #451 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #446 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #455 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_21]])]) -> Gen[_coconut_typevar_A_21]:  #455 (line in Coconut source)
    """
    frequency :: MonadGen m => [(Int, m a)] -> m a
    -- one of the generators, in proportion to their weights, shrinking
    --  towards the first
    """  #460 (line in Coconut source)
    _coconut_where_items_3 = _nonempty("frequency", weighted)  #464 (line in Coconut source)
    _coconut_where_totals_0 = (list)(scan((_coconut.operator.add), [w for w, _ in _coconut_where_items_3]))  #465 (line in Coconut source)


    return _coconut_tail_call_of(shrink(lambda n: (takewhile)(_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ()), _coconut_where_totals_0), integral_(_Range.constant(1, _coconut_where_totals_0[-1]))).__bind__)(  #461 (line in Coconut source)
        lambda n: next((g for total, (_w, g) in zip(_coconut_where_totals_0, _coconut_where_items_3) if n <= total)))  #462 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #455 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #468 (line in Coconut source)

@_coconut_tco  #479 (line in Coconut source)
def recursive(  #468 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.List[Gen[_coconut_typevar_A_22]]], Gen[_coconut_typevar_A_22]],  #469 (line in Coconut source)
    nonrecursive: _coconut.typing.Iterable[Gen[_coconut_typevar_A_22]],  #470 (line in Coconut source)
    recursive_gens: _coconut.typing.Callable[[], _coconut.typing.Iterable[Gen[_coconut_typevar_A_22]]]  #471 (line in Coconut source)
    ) -> Gen[_coconut_typevar_A_22]:  #472 (line in Coconut source)
    """
    recursive :: MonadGen m => ([m a] -> m a) -> [m a] -> [m a] -> m a
    -- combines the generators (with choice, for example), using the
    --  recursive ones only while the size is more than 1, and halving it
    --  for them. Python is strict, so those come from a function, which can
    --  mention the generator that's being defined.
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: combine(  #480 (line in Coconut source)
        list(nonrecursive) + ([] if size <= 1 else [small(g) for g in recursive_gens()])))  #481 (line in Coconut source)


#: unicode :: MonadGen m => m Char
#: -- any character but the surrogates and the last two of the first 65536
if not TYPE_CHECKING: _coconut_lazy_annotate_def(recursive)  #468 (line in Coconut source)


unicode: Gen[str] = frequency([  #487 (line in Coconut source)
    (55296, enum("\0", "\ud7ff")),  #488 (line in Coconut source)
    (8190, enum("\ue000", "\ufffd")),  #489 (line in Coconut source)
    (1048576, enum("\U00010000", "\U0010ffff"))])  #490 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #487 (line in Coconut source)

#: unicodeAll :: MonadGen m => m Char
#: -- any character, even those that aren't allowed in text
unicodeAll: Gen[str] = enumBounded(str)  #495 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #495 (line in Coconut source)


# Conditions:


#: discard :: MonadGen m => m a
discard: Gen[T.Any] = GenT(_P.Discard())  #502 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #502 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #509 (line in Coconut source)
def ensure(pred: _coconut.typing.Callable[[_coconut_typevar_A_23], bool], g: Gen[_coconut_typevar_A_23]) -> Gen[_coconut_typevar_A_23]:  #505 (line in Coconut source)
    """
    ensure :: MonadGen m => (a -> Bool) -> m a -> m a
    -- discards what pred is False for (_filter tries again instead)
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(asGenT(g).__bind__)(lambda x: constant(x) if pred(x) else discard)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensure)  #505 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #513 (line in Coconut source)

@_coconut_tco  #517 (line in Coconut source)
def _filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_24], bool], g: Gen[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #513 (line in Coconut source)
    """
    filter :: (MonadGen m, GenBase m ~ Identity) => (a -> Bool) -> m a -> m a
    -- generates bigger values, up to 100 times, until pred is True for one
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(lambda x: Just(x) if pred(x) else nothing, g)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filter)  #513 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #521 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #521 (line in Coconut source)

@_coconut_tco  #525 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_25], Maybe[_coconut_typevar_B_4]], g: Gen[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_B_4]:  #521 (line in Coconut source)
    """
    mapMaybe :: (MonadGen m, GenBase m ~ Identity) => (a -> Maybe b) -> m a -> m b
    -- filter and fmap in one
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(_retry)(func, asGenT(g), 0)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def _retry(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], g: Gen[T.Any], tries: int) -> Gen[T.Any]:  #529 (line in Coconut source)
    if TYPE_CHECKING:  #530 (line in Coconut source)
        _coconut_lambda_0 = (  #532 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #531 (line in Coconut source)
                mapGenT(_coconut_partial(_Tree.mapMaybe, func), frozen)  #532 (line in Coconut source)
                if (isinstance)(func(x), Just)  #533 (line in Coconut source)
                else _retry(func, g, tries + 1))) for  #534 (line in Coconut source)
            [x, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #531 (line in Coconut source)
    else:  #530 (line in Coconut source)
        @_coconut_tco  #530 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #530 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #530 (line in Coconut source)
                _coconut_match_set_name_frozen = _coconut.unmatched  #530 (line in Coconut source)
                x = _coconut.unmatched  #530 (line in Coconut source)
                frozen = _coconut.unmatched  #530 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #533 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #530 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #530 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, frozen))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #530 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #530 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, frozen))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #530 (line in Coconut source)
            _coconut_match_set_name_frozen = _coconut_match_temp_16[1]  #530 (line in Coconut source)
            if _coconut_match_kwargs:  #530 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, frozen))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
            x = _coconut_match_set_name_x  #530 (line in Coconut source)
            frozen = _coconut_match_set_name_frozen  #530 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #530 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, frozen))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)
            if (isinstance)(func(x), Just):  #533 (line in Coconut source)
                return _coconut_tail_call_of(mapGenT)(_coconut_partial(_Tree.mapMaybe, func), frozen)  #532 (line in Coconut source)
            return _coconut_tail_call_of(_retry)(func, g, tries + 1)  #534 (line in Coconut source)

    if tries > 100:  #530 (line in Coconut source)
        return discard  #530 (line in Coconut source)
    return _coconut_tail_call_of(freeze(scale((_coconut_complex_partial(_coconut.operator.add, {1: 2 * tries}, 2, ())), g)).__bind__)(  #530 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #531 (line in Coconut source)
            mapGenT(_coconut_partial(_Tree.mapMaybe, func), frozen)  #532 (line in Coconut source)
            if (isinstance)(func(x), Just)  #533 (line in Coconut source)
            else _retry(func, g, tries + 1))) for  #534 (line in Coconut source)
        [x, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retry)  #529 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #539 (line in Coconut source)

@_coconut_tco  #543 (line in Coconut source)
def just(g: Gen[Maybe[_coconut_typevar_A_26]]) -> Gen[_coconut_typevar_A_26]:  #539 (line in Coconut source)
    """
    just :: (MonadGen m, GenBase m ~ Identity) => m (Maybe a) -> m a
    -- tries again until g gives a Just
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, g)  #544 (line in Coconut source)


# Collections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(just)  #539 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #550 (line in Coconut source)

@_coconut_tco  #554 (line in Coconut source)
def maybe(g: Gen[_coconut_typevar_A_27]) -> Gen[Maybe[_coconut_typevar_A_27]]:  #550 (line in Coconut source)
    """
    maybe :: MonadGen m => m a -> m (Maybe a)
    -- mostly Justs, more so as the size grows
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(sized)(  #555 (line in Coconut source)
        lambda size: frequency([(2, constant(nothing)), (1 + size, asGenT(g).__fmap__(Just))]))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe)  #550 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #560 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #560 (line in Coconut source)

@_coconut_tco  #564 (line in Coconut source)
def either(g1: Gen[_coconut_typevar_A_28], g2: Gen[_coconut_typevar_B_5]) -> Gen[Either[_coconut_typevar_A_28, _coconut_typevar_B_5]]:  #560 (line in Coconut source)
    """
    either :: MonadGen m => m a -> m b -> m (Either a b)
    -- mostly Rights, more so as the size grows
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(sized)(  #565 (line in Coconut source)
        lambda size: frequency(  #566 (line in Coconut source)
            [(2, asGenT(g1).__fmap__(Left)), (1 + size, asGenT(g2).__fmap__(Right))]))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #560 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #572 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #572 (line in Coconut source)

@_coconut_tco  #576 (line in Coconut source)
def either_(g1: Gen[_coconut_typevar_A_29], g2: Gen[_coconut_typevar_B_6]) -> Gen[Either[_coconut_typevar_A_29, _coconut_typevar_B_6]]:  #572 (line in Coconut source)
    """
    either_ :: MonadGen m => m a -> m b -> m (Either a b)
    -- as many of each
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(choice)([asGenT(g1).__fmap__(Left), asGenT(g2).__fmap__(Right)])  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either_)  #572 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #580 (line in Coconut source)

@_coconut_tco  #584 (line in Coconut source)
def _list(r: Range[int], g: Gen[_coconut_typevar_A_30]) -> Gen[T.List[_coconut_typevar_A_30]]:  #580 (line in Coconut source)
    """
    list :: MonadGen m => Range Int -> m a -> m [a]
    -- shrinks by leaving out elements as well as by shrinking them
    """  #584 (line in Coconut source)
    program = _program_of(g)  #585 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: ensure(  #586 (line in Coconut source)
        (lambda xs: len(xs) >= _Range.lowerBound(size, r)),  #587 (line in Coconut source)
        integral_(r).__bind__(lambda n: GenT(_P.Collect((program,) * n, _Tree.interleave)))))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #580 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def string(r: Range[int], g: Gen[str]) -> Gen[str]:  #592 (line in Coconut source)
    """
    string :: MonadGen m => Range Int -> m Char -> m String
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(fmap)("".join, _list(r, g))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #592 (line in Coconut source)


text = string  #599 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def utf8(r: Range[int], g: Gen[str]) -> Gen[bytes]:  #602 (line in Coconut source)
    """
    utf8 :: MonadGen m => Range Int -> m Char -> m ByteString
    -- text, encoded as UTF-8
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), string(r, g))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8)  #602 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _bytes(r: Range[int]) -> Gen[bytes]:  #610 (line in Coconut source)
    """
    bytes :: MonadGen m => Range Int -> m ByteString
    -- half of the time, only lowercase letters
    """  #614 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(bytes, choice([  #615 (line in Coconut source)
        _list(r, integral(_Range.constant(ord("a"), ord("z")))),  #616 (line in Coconut source)
        _list(r, integral(_Range.constant(0, 255)))]))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #610 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #621 (line in Coconut source)

@_coconut_tco  #624 (line in Coconut source)
def seq(r: Range[int], g: Gen[_coconut_typevar_A_31]) -> Gen[Seq[_coconut_typevar_A_31]]:  #621 (line in Coconut source)
    """
    seq :: MonadGen m => Range Int -> m a -> m (Seq a)
    """  #624 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda xs: Seq(*xs), _list(r, g))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #621 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #628 (line in Coconut source)

@_coconut_tco  #631 (line in Coconut source)
def nonEmpty(r: Range[int], g: Gen[_coconut_typevar_A_32]) -> Gen[NonEmpty[_coconut_typevar_A_32]]:  #628 (line in Coconut source)
    """
    nonEmpty :: MonadGen m => Range Int -> m a -> m (NonEmpty a)
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of(_list(r.__fmap__(_coconut_partial(max, 1)), g).__fmap__)(_to_non_empty)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #628 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #635 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #635 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def _map(r: Range[int], g: Gen[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])]) -> Gen[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #635 (line in Coconut source)
    """
    map :: (MonadGen m, Ord k) => Range Int -> m (k, v) -> m (Map k v)
    -- as many keys as the range says, all different
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(sized)(lambda size: ensure(  #640 (line in Coconut source)
        (lambda m: len(m) >= _Range.lowerBound(size, r)),  #641 (line in Coconut source)
        shrink(  #642 (line in Coconut source)
            _Shrink.list_,  #643 (line in Coconut source)
            integral_(r).__bind__(lambda n: _unique_by_key(n, asGenT(g), {}, 0)))  #644 (line in Coconut source)
        .__bind__(_sequence).__fmap__(frozendict)))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #635 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def _unique_by_key(  #650 (line in Coconut source)
    n: int,  #651 (line in Coconut source)
    g: Gen[T.Any],  #652 (line in Coconut source)
    found: T.Any,  #653 (line in Coconut source)
    tries: int  #654 (line in Coconut source)
    ) -> Gen[T.List[Gen[T.Any]]]:  #655 (line in Coconut source)
    """Generators for n items with different keys, each already run (so all they do is shrink)."""  #656 (line in Coconut source)
    if len(found) >= n:  #657 (line in Coconut source)
        return _coconut_tail_call_of(constant)(list(found.values())[:n])  #657 (line in Coconut source)
    if tries > 100:  #657 (line in Coconut source)
        return discard  #657 (line in Coconut source)
    return _coconut_tail_call_of(_sequence([freeze(g),] * n).__bind__)(lambda items: _unique_by_key(  #658 (line in Coconut source)
            n, g, reduce(lambda acc, item: _with_item(acc, *item), items, found), tries + 1))  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique_by_key)  #650 (line in Coconut source)


def _with_item(found: T.Any, item: (_coconut.typing.Tuple[T.Any, T.Any]), frozen: Gen[T.Any]) -> T.Any:  #664 (line in Coconut source)
    return found if item[0] in found else {**found, item[0]: frozen}  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_item)  #664 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def _sequence(gens: _coconut.typing.Iterable[Gen[T.Any]]) -> Gen[T.Any]:  #668 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(sequence(list(gens)), _nullGen)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #668 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #673 (line in Coconut source)

@_coconut_tco  #676 (line in Coconut source)
def _set(r: Range[int], g: Gen[_coconut_typevar_A_33]) -> Gen[frozenset[_coconut_typevar_A_33]]:  #673 (line in Coconut source)
    """
    set :: (MonadGen m, Ord a) => Range Int -> m a -> m (Set a)
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(frozenset, _map(r, fmap(lambda x: (x, ()), asGenT(g))))  #677 (line in Coconut source)


# Subterms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #673 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #683 (line in Coconut source)

@_coconut_tco  #688 (line in Coconut source)
def freeze(g: Gen[_coconut_typevar_A_34]) -> Gen[(_coconut.typing.Tuple[_coconut_typevar_A_34, Gen[_coconut_typevar_A_34]])]:  #683 (line in Coconut source)
    """
    freeze :: MonadGen m => m a -> m (a, m a)
    -- generates a value once, without its shrinks, along with a generator
    --  that always gives it, and does have them
    """  #688 (line in Coconut source)
    return _coconut_tail_call_of(mapGenT)(lambda node: Node((node.value, GenT(_P.of_step(node)))), g)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #683 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #692 (line in Coconut source)

@_coconut_tco  #697 (line in Coconut source)
def subtermList(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_35]], func: _coconut.typing.Callable[[T.List[_coconut_typevar_A_35]], Gen[_coconut_typevar_A_35]]) -> Gen[_coconut_typevar_A_35]:  #692 (line in Coconut source)
    """
    subtermMVec :: MonadGen m => Vec n (m a) -> (Vec n a -> m a) -> m a
    -- what func gives for a value from each generator, which can shrink to
    --  any one of those values
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(shrink(_one_subterm, _sequence((freeze(g).__fmap__(_coconut.operator.itemgetter((1))) for g in gens))).__bind__)(  #698 (line in Coconut source)
        lambda found: found if (_coconut.isinstance)(found, GenT) else _sequence(found).__bind__(func))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermList)  #692 (line in Coconut source)


if TYPE_CHECKING:  #703 (line in Coconut source)
    def _one_subterm(found: T.Any) -> _coconut.typing.Iterable[T.Any]:  #703 (line in Coconut source)

        if _coconut.isinstance(found, GenT):  #705 (line in Coconut source)
            return []  #705 (line in Coconut source)
        gens = found  #706 (line in Coconut source)
        return gens  #706 (line in Coconut source)


else:  #703 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #703 (line in Coconut source)
    def _one_subterm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #703 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #703 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #703 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #703 (line in Coconut source)
        if not _coconut_match_check_3:  #705 (line in Coconut source)
            if _coconut_match_args_len == 1:  #705 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], GenT):  #705 (line in Coconut source)
                    if not _coconut_match_kwargs:  #705 (line in Coconut source)
                        _coconut_match_check_3 = True  #705 (line in Coconut source)
            if _coconut_match_check_3:  #705 (line in Coconut source)

                return []  #705 (line in Coconut source)

        if not _coconut_match_check_3:  #706 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("gens" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("gens")  #706 (line in Coconut source)
                _coconut_match_set_name_gens = _coconut_match_temp_17  #706 (line in Coconut source)
                if not _coconut_match_kwargs:  #706 (line in Coconut source)
                    _coconut_match_check_3 = True  #706 (line in Coconut source)
            if _coconut_match_check_3:  #706 (line in Coconut source)
                gens = _coconut_match_set_name_gens  #706 (line in Coconut source)

                return gens  #706 (line in Coconut source)



        if _coconut_match_check_3 is False:  #703 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one_subterm', _coconut_match_args, _coconut_match_kwargs)  #703 (line in Coconut source)




_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #709 (line in Coconut source)

@_coconut_tco  #712 (line in Coconut source)
def subtermM(g: Gen[_coconut_typevar_A_36], func: _coconut.typing.Callable[[_coconut_typevar_A_36], Gen[_coconut_typevar_A_36]]) -> Gen[_coconut_typevar_A_36]:  #709 (line in Coconut source)
    """
    subtermM :: MonadGen m => m a -> (a -> m a) -> m a
    """  #712 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g,], lambda xs: func(*xs))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM)  #709 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #716 (line in Coconut source)

@_coconut_tco  #721 (line in Coconut source)
def subterm(g: Gen[_coconut_typevar_A_37], func: _coconut.typing.Callable[[_coconut_typevar_A_37], _coconut_typevar_A_37]) -> Gen[_coconut_typevar_A_37]:  #716 (line in Coconut source)
    """
    subterm :: MonadGen m => m a -> (a -> a) -> m a
    -- func of what g gives, which can shrink to just that, for generating
    --  recursive data: e.g. subterm(expr, Neg)
    """  #721 (line in Coconut source)
    return _coconut_tail_call_of(subtermM)(g, _coconut_base_compose(func, (constant, 0, False)))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm)  #716 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #725 (line in Coconut source)

@_coconut_tco  #728 (line in Coconut source)
def subtermM2(g1: Gen[_coconut_typevar_A_38], g2: Gen[_coconut_typevar_A_38], func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_A_38], Gen[_coconut_typevar_A_38]]) -> Gen[_coconut_typevar_A_38]:  #725 (line in Coconut source)
    """
    subtermM2 :: MonadGen m => m a -> m a -> (a -> a -> m a) -> m a
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g1, g2], lambda xs: func(*xs))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM2)  #725 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #732 (line in Coconut source)

@_coconut_tco  #736 (line in Coconut source)
def subterm2(g1: Gen[_coconut_typevar_A_39], g2: Gen[_coconut_typevar_A_39], func: _coconut.typing.Callable[[_coconut_typevar_A_39, _coconut_typevar_A_39], _coconut_typevar_A_39]) -> Gen[_coconut_typevar_A_39]:  #732 (line in Coconut source)
    """
    subterm2 :: MonadGen m => m a -> m a -> (a -> a -> a) -> m a
    -- e.g. subterm2(expr, expr, Add)
    """  #736 (line in Coconut source)
    return _coconut_tail_call_of(subtermM2)(g1, g2, _coconut_base_compose(func, (constant, 0, False)))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm2)  #732 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #740 (line in Coconut source)

@_coconut_tco  #748 (line in Coconut source)
def subtermM3(  #740 (line in Coconut source)
    g1: Gen[_coconut_typevar_A_40],  #741 (line in Coconut source)
    g2: Gen[_coconut_typevar_A_40],  #742 (line in Coconut source)
    g3: Gen[_coconut_typevar_A_40],  #743 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_40, _coconut_typevar_A_40, _coconut_typevar_A_40], Gen[_coconut_typevar_A_40]]  #744 (line in Coconut source)
    ) -> Gen[_coconut_typevar_A_40]:  #745 (line in Coconut source)
    """
    subtermM3 :: MonadGen m => m a -> m a -> m a -> (a -> a -> a -> m a) -> m a
    """  #748 (line in Coconut source)
    return _coconut_tail_call_of(subtermList)([g1, g2, g3], lambda xs: func(*xs))  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtermM3)  #740 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #752 (line in Coconut source)

@_coconut_tco  #755 (line in Coconut source)
def subterm3(g1: Gen[_coconut_typevar_A_41], g2: Gen[_coconut_typevar_A_41], g3: Gen[_coconut_typevar_A_41], func: _coconut.typing.Callable[[_coconut_typevar_A_41, _coconut_typevar_A_41, _coconut_typevar_A_41], _coconut_typevar_A_41]) -> Gen[_coconut_typevar_A_41]:  #752 (line in Coconut source)
    """
    subterm3 :: MonadGen m => m a -> m a -> m a -> (a -> a -> a -> a) -> m a
    """  #755 (line in Coconut source)
    return _coconut_tail_call_of(subtermM3)(g1, g2, g3, _coconut_base_compose(func, (constant, 0, False)))  #756 (line in Coconut source)


# Combinations of a list's elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subterm3)  #752 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #762 (line in Coconut source)

@_coconut_tco  #766 (line in Coconut source)
def subsequence(xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> Gen[T.List[_coconut_typevar_A_42]]:  #762 (line in Coconut source)
    """
    subsequence :: MonadGen m => [a] -> m [a]
    -- some of xs, in the same order
    """  #766 (line in Coconut source)
    return _coconut_tail_call_of(shrink)(  #767 (line in Coconut source)
        _Shrink.list_,  #768 (line in Coconut source)
        T.cast(T.Any, (asActionOf)(filterM(const(bool_), list(xs)), _nullGen)))  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequence)  #762 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #773 (line in Coconut source)

@_coconut_tco  #776 (line in Coconut source)
def subset(xs: T.AbstractSet[_coconut_typevar_A_43]) -> Gen[frozenset[_coconut_typevar_A_43]]:  #773 (line in Coconut source)
    """
    subset :: MonadGen m => Set a -> m (Set a)
    """  #776 (line in Coconut source)
    return _coconut_tail_call_of(subsequence(toList(xs)).__fmap__)(frozenset)  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subset)  #773 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #780 (line in Coconut source)

@_coconut_tco  #784 (line in Coconut source)
def shuffle(xs: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> Gen[T.List[_coconut_typevar_A_44]]:  #780 (line in Coconut source)
    """
    shuffle :: MonadGen m => [a] -> m [a]
    -- xs in a random order, shrinking towards the one that they're in
    """  #784 (line in Coconut source)
    # (as in Haskell, each choice of the next one shrinks towards the first left)
    return _coconut_tail_call_of(_shuffled)(tuple(xs), ())  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #780 (line in Coconut source)


@_coconut_tco  #789 (line in Coconut source)
def _shuffled(xs: T.Tuple[T.Any, ...], done: T.Any) -> Gen[T.List[T.Any]]:  #789 (line in Coconut source)
    if not xs:  #790 (line in Coconut source)
        return _coconut_tail_call_of(constant)((list)((reversed)([_coconut_obj[0] for _coconut_obj in (takewhile)(((lambda _: _ != ()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != ())), (iterate)(_coconut.operator.itemgetter((1)), done))])))  #790 (line in Coconut source)
    return _coconut_tail_call_of(integral(_Range.constant(0, len(xs) - 1)).__bind__)(  #791 (line in Coconut source)
            lambda i: _shuffled(xs[:i] + xs[i + 1:], (xs[i], done)))  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffled)  #789 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #797 (line in Coconut source)

@_coconut_tco  #800 (line in Coconut source)
def shuffleSeq(xs: Seq[_coconut_typevar_A_45]) -> Gen[Seq[_coconut_typevar_A_45]]:  #797 (line in Coconut source)
    """
    shuffleSeq :: MonadGen m => Seq a -> m (Seq a)
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda ys: Seq(*ys), shuffle(xs))  #801 (line in Coconut source)


# Looking at what a generator gives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffleSeq)  #797 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #807 (line in Coconut source)

@_coconut_tco  #811 (line in Coconut source)
def sample(g: Gen[_coconut_typevar_A_46]) -> IO[_coconut_typevar_A_46]:  #807 (line in Coconut source)
    """
    sample :: MonadIO m => Gen a -> m a
    -- one value, at size 30
    """  #811 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sampled(g, 100))  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #807 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def _sampled(g: Gen[T.Any], tries: int) -> T.Any:  #815 (line in Coconut source)
    while True:  #815 (line in Coconut source)
        if tries <= 0:  #816 (line in Coconut source)
            raise ValueError(  #817 (line in Coconut source)
                "Hedgehog.Gen.sample: too many discards, could not generate a sample")  #818 (line in Coconut source)
        found = evalGen(30, unIO(_Seed.random), g)  #820 (line in Coconut source)
        if (isinstance)(found, Just):  #821 (line in Coconut source)
            return found.x.value  #821 (line in Coconut source)
        try:  #821 (line in Coconut source)
            _coconut_tre_check_0 = _sampled is _coconut_recursive_func_0  #821 (line in Coconut source)
        except _coconut.NameError:  #821 (line in Coconut source)
            _coconut_tre_check_0 = False  #821 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #821 (line in Coconut source)
            (g, tries,) = (g, tries - 1,)  #821 (line in Coconut source)
            continue  #821 (line in Coconut source)
        else:  #821 (line in Coconut source)
            return _coconut_tail_call_of(_sampled)(g, tries - 1)  #821 (line in Coconut source)
        return None  #815 (line in Coconut source)


_coconut_recursive_func_0 = _sampled  #815 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sampled)  #815 (line in Coconut source)


@_coconut_tco  #824 (line in Coconut source)
def _print(g: Gen[T.Any]) -> IO[Unit]:  #824 (line in Coconut source)
    """
    print :: (MonadIO m, Show a) => Gen a -> m ()
    -- a value and what it shrinks to
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(_Seed.random.__bind__)(lambda seed: printWith(30, seed, g))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_print)  #824 (line in Coconut source)


@_coconut_tco  #832 (line in Coconut source)
def printWith(size: Size, seed: Seed, g: Gen[T.Any]) -> IO[Unit]:  #832 (line in Coconut source)
    """
    printWith :: (MonadIO m, Show a) => Size -> Seed -> Gen a -> m ()
    """  #835 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(_outcome(evalGen(size, seed, g)))  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printWith)  #832 (line in Coconut source)


if TYPE_CHECKING:  #839 (line in Coconut source)
    def _outcome(found: Maybe[Node[T.Any]]) -> str:  #839 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #841 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #841 (line in Coconut source)
            node = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #841 (line in Coconut source)
            return "\n".join([  #841 (line in Coconut source)
                "=== Outcome ===",  #842 (line in Coconut source)
                show(node.value),  #843 (line in Coconut source)
                "=== Shrinks ===",  #844 (line in Coconut source)
                *[show(c.value) for c in _Tree.forced(node)],  #845 (line in Coconut source)
                ""])  #846 (line in Coconut source)
        return "=== Outcome ===\n<discard>\n"  #848 (line in Coconut source)


else:  #839 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[Node[T.Any]]', "return": 'str'})  #839 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #839 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #839 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #839 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #839 (line in Coconut source)
        if not _coconut_match_check_4:  #841 (line in Coconut source)
            if _coconut_match_args_len == 1:  #841 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #841 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #841 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #841 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #841 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_19[0]  #841 (line in Coconut source)
                        if not _coconut_match_kwargs:  #841 (line in Coconut source)
                            _coconut_match_check_4 = True  #841 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #841 (line in Coconut source)
                        _coconut_match_check_4 = None  #841 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_18, Just, 'Just', 1, ())  #841 (line in Coconut source)
            if _coconut_match_check_4:  #841 (line in Coconut source)
                node = _coconut_match_set_name_node  #841 (line in Coconut source)

                return "\n".join([  #841 (line in Coconut source)
                    "=== Outcome ===",  #842 (line in Coconut source)
                    show(node.value),  #843 (line in Coconut source)
                    "=== Shrinks ===",  #844 (line in Coconut source)
                    *[show(c.value) for c in _Tree.forced(node)],  #845 (line in Coconut source)
                    ""])  #846 (line in Coconut source)

        if not _coconut_match_check_4:  #848 (line in Coconut source)
            if _coconut_match_args_len == 1:  #848 (line in Coconut source)
                if not _coconut_match_kwargs:  #848 (line in Coconut source)
                    _coconut_match_check_4 = True  #848 (line in Coconut source)
            if _coconut_match_check_4:  #848 (line in Coconut source)

                return "=== Outcome ===\n<discard>\n"  #848 (line in Coconut source)



        if not _coconut_match_check_4:  #839 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #839 (line in Coconut source)




@_coconut_tco  #851 (line in Coconut source)
def printTree(g: Gen[T.Any]) -> IO[Unit]:  #851 (line in Coconut source)
    """
    printTree :: (MonadIO m, Show a) => Gen a -> m ()
    -- a value and all the ways that it can shrink, as a tree
    """  #855 (line in Coconut source)
    return _coconut_tail_call_of(_Seed.random.__bind__)(lambda seed: printTreeWith(30, seed, g))  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTree)  #851 (line in Coconut source)


@_coconut_tco  #859 (line in Coconut source)
def printTreeWith(size: Size, seed: Seed, g: Gen[T.Any]) -> IO[Unit]:  #859 (line in Coconut source)
    """
    printTreeWith :: (MonadIO m, Show a) => Size -> Seed -> Gen a -> m ()
    """  #862 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(renderTree(size, seed, g))  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTreeWith)  #859 (line in Coconut source)


@_coconut_tco  #866 (line in Coconut source)
def renderTree(size: Size, seed: Seed, g: Gen[T.Any]) -> str:  #866 (line in Coconut source)
    """
    renderTree :: Show a => Size -> Seed -> Gen a -> String
    """  #869 (line in Coconut source)
    _coconut_where_node_1 = evalGen(size, seed, g)  #875 (line in Coconut source)

    if (isinstance)(_coconut_where_node_1, Just):  #872 (line in Coconut source)
        return _coconut_tail_call_of(_Tree.render)(_Tree.mapNode(show, _coconut_where_node_1.x))  #871 (line in Coconut source)
    return "<discard>"  #873 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTree)  #866 (line in Coconut source)
