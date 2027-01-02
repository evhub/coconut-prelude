#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x544b2dae

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Machine/Plan.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Plan: writing a machine as a program.

    @do
    async def pairs() -> Plan[Is[int], (int; int), Unit]:
        x = await await_
        y = await await_
        return yield_((x, y))

    run(source(range(4)) ~> repeatedly(pairs())) == [(0, 1), (2, 3)]

A plan stops the machine if there isn't any input for an await_, unless it's in
an alt, whose other side goes on then. Data.Machine.Type's construct,
repeatedly, and unfoldPlan make machines from plans.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import Pure as _PurePlaceholder  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #28 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #29 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #29 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #29 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #29 (line in Coconut source)
from prelude.Data.Machine.Type import Stop  #29 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #29 (line in Coconut source)
from prelude.Data.Machine.Type import force  #29 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_PlanT: 'PlanT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #32 (line in Coconut source)
class _coconut_union_PlanT(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #32 (line in Coconut source)
    """
    newtype PlanT k o m a
    -- a program that awaits what it asks for with requests of type K, yields
    --  Os, and results in an A: a MonadPlus, MonadTrans, MonadIO, and MonadFail
    --  (which stops)
    """  #38 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_PlanT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PlanT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('_Done', '_Fail', '_Yield', '_Await', '_Lift', '_Bind', '_Alt')  #32 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    def __pure__(x: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #49 (line in Coconut source)
        return _Done(x)  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __lift__(m: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #52 (line in Coconut source)
        return _Lift(m)  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __liftIO__(io: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #55 (line in Coconut source)
        return _Lift(liftIO(io))  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __fail__(_: str) -> PlanT[T.Any, T.Any, T.Any]:  #58 (line in Coconut source)
        return _Fail()  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __empty__() -> PlanT[T.Any, T.Any, T.Any]:  #61 (line in Coconut source)
        return _Fail()  #61 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return _Bind(  #63 (line in Coconut source)
            self, _coconut_base_compose(func, (_Done, 0, False)))  #64 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_1]]) -> PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        return _Bind(self, func)  #70 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]], other: PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_2]) -> PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return _Alt(self, other)  #75 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return "<PlanT>"  #77 (line in Coconut source)


    #: type Plan k o a = forall m. PlanT k o m a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PlanT = _coconut.class_named(_coconut_py_str('PlanT'))(_coconut_union_PlanT)  #32 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields__Done(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('x',)  #39 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Done[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def x(self) -> 'T.Any':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields__Done(_coconut.NamedTuple("_Done", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class _Done(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('x',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        x: T.Any  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #39 (line in Coconut source)
class _Fail(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.collections.namedtuple("_Fail", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #40 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #40 (line in Coconut source)
        __iter_getitem__ = None  #40 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #41 (line in Coconut source)
        __match_args__ = ('x',)  #41 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Yield[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def x(self) -> 'T.Any':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.NamedTuple("_Yield", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class _Yield(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('x',)  #41 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        x: T.Any  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #41 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #41 (line in Coconut source)
        __iter_getitem__ = None  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #41 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields__Await(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('request',)  #42 (line in Coconut source)
        def __new__(cls, request: 'T.Any') -> '_Await[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def request(self) -> 'T.Any':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields__Await(_coconut.NamedTuple("_Await", [("request", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class _Await(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('request',)  #42 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        request: T.Any  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (request,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #42 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #42 (line in Coconut source)
        __iter_getitem__ = None  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('request',))  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('action',)  #43 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> '_Lift[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def action(self) -> 'T.Any':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.NamedTuple("_Lift", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class _Lift(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('action',)  #43 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        action: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #43 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #43 (line in Coconut source)
        __iter_getitem__ = None  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #43 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #44 (line in Coconut source)
        __match_args__ = ('plan', 'func')  #44 (line in Coconut source)
        def __new__(cls, plan: 'T.Any', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def plan(self) -> 'T.Any':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.NamedTuple("_Bind", [("plan", 'T.Any'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class _Bind(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('plan', 'func')  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        plan: T.Any  #44 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (plan, func,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #44 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #44 (line in Coconut source)
        __iter_getitem__ = None  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('plan', 'func'))  #44 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('plan', 'other')  #45 (line in Coconut source)
        def __new__(cls, plan: 'T.Any', other: 'T.Any') -> '_Alt[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def plan(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def other(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("plan", 'T.Any'), ("other", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class _Alt(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('plan', 'other')  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        plan: T.Any  #45 (line in Coconut source)
        other: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (plan, other,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('plan', 'other'))  #45 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    PlanT: _coconut.typing.TypeAlias = _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]]  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_PlanT.__union_variants__ = (_Done, _Fail, _Yield, _Await, _Lift, _Bind, _Alt)  #32 (line in Coconut source)
    _coconut_union_PlanT.__union__ = _coconut_union_PlanT  #32 (line in Coconut source)
    PlanT = _coconut_union_PlanT  #32 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    Plan = _coconut.TypeAliasType("Plan", 'PlanT[_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1]', type_params=(_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    Plan = _coconut_type_alias('Plan', 'PlanT[_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1,))  #81 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    _P = _coconut.TypeAliasType("_P", 'PlanT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _P = _coconut_type_alias('_P', 'PlanT[T.Any, T.Any, T.Any]', _coconut.globals())  #82 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #83 (line in Coconut source)



# What's left of a plan is a linked list of frames, innermost first, and what
#  machine to go on with at the end of it.


class _coconut_union__Frame(_coconut.union_base):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Else]], ...]]'  #90 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #90 (line in Coconut source)
    else:  #90 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Else')  #90 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #90 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('func',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #91 (line in Coconut source)
class _Else(_coconut_union__Frame, _coconut.NamedTuple("_Else", [("plan", 'T.Any')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('plan',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        plan: T.Any  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (plan,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('plan',))  #92 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _Then | _Else  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Else)  #90 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #90 (line in Coconut source)
    _Frame = _coconut_union__Frame  #90 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def machineOf(plan: T.Any, frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #95 (line in Coconut source)
    """The machine that does what a plan says, and then goes on with end(its result)."""  #96 (line in Coconut source)
    while True:  #95 (line in Coconut source)
        _coconut_case_match_to_0 = (asTypeOf)(plan, _done)  #96 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #98 (line in Coconut source)
            inner = _coconut.unmatched  #98 (line in Coconut source)
            func = _coconut.unmatched  #98 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #98 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #98 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #98 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #98 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0[1]  #98 (line in Coconut source)
                _coconut_case_match_check_0 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_0:  #98 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #98 (line in Coconut source)
            func = _coconut_match_set_name_func  #98 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
            try:  #99 (line in Coconut source)
                _coconut_tre_check_0 = machineOf is _coconut_recursive_func_0  #99 (line in Coconut source)
            except _coconut.NameError:  #99 (line in Coconut source)
                _coconut_tre_check_0 = False  #99 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #99 (line in Coconut source)
                (plan, frames, end,) = (inner, (_Then(func), frames), end,)  #99 (line in Coconut source)
                continue  #99 (line in Coconut source)
            else:  #99 (line in Coconut source)
                return _coconut_tail_call_of(machineOf)(inner, (_Then(func), frames), end)  #99 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_other = _coconut.unmatched  #100 (line in Coconut source)
                inner = _coconut.unmatched  #100 (line in Coconut source)
                other = _coconut.unmatched  #100 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #100 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_1[1]  #100 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_case_match_check_0:  #100 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #100 (line in Coconut source)
                other = _coconut_match_set_name_other  #100 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
                try:  #101 (line in Coconut source)
                    _coconut_tre_check_0 = machineOf is _coconut_recursive_func_0  #101 (line in Coconut source)
                except _coconut.NameError:  #101 (line in Coconut source)
                    _coconut_tre_check_0 = False  #101 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #101 (line in Coconut source)
                    (plan, frames, end,) = (inner, (_Else(other), frames), end,)  #101 (line in Coconut source)
                    continue  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    return _coconut_tail_call_of(machineOf)(inner, (_Else(other), frames), end)  #101 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #102 (line in Coconut source)
                x = _coconut.unmatched  #102 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Yield):  #102 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Yield, '_Yield', 1)  #102 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #102 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_case_match_check_0:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(x, Later(lambda: _return((), frames, end)))  #103 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
                _coconut_match_set_name_request = _coconut.unmatched  #104 (line in Coconut source)
                request = _coconut.unmatched  #104 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Await):  #104 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Await, '_Await', 1)  #104 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #104 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_match_temp_3[0]  #104 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_case_match_check_0:  #104 (line in Coconut source)
                request = _coconut_match_set_name_request  #104 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
                return _coconut_tail_call_of(Await)(  #105 (line in Coconut source)
                    lambda x: _return(x, frames, end), request, Later(lambda: _give_up(frames, end)))  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
            if not TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, _Lift)  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #108 (line in Coconut source)
                    x = _coconut.unmatched  #108 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Lift)):  #108 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lift, '_Lift', 1)  #108 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #108 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #108 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, _PurePlaceholder if TYPE_CHECKING or _coconut_type(_PurePlaceholder) is _coconut_type else _coconut_checkable(_PurePlaceholder)):  #108 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #108 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_6[0]  #108 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_case_match_check_0:  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  #108 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, frames, end)  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut.unmatched  #110 (line in Coconut source)
                    action = _coconut.unmatched  #110 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Lift)):  #110 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lift, '_Lift', 1)  #110 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_7[0]  #110 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_case_match_check_0:  #110 (line in Coconut source)
                    action = _coconut_match_set_name_action  #110 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
                return _coconut_tail_call_of(Acting)(fmap(lambda x: _return(x, frames, end), action))  #111 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #112 (line in Coconut source)
                x = _coconut.unmatched  #112 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Done):  #112 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Done, '_Done', 1)  #112 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #112 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_0:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, frames, end)  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)(frames, end)  #115 (line in Coconut source)
        return None  #95 (line in Coconut source)

_coconut_recursive_func_0 = machineOf  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(machineOf)  #95 (line in Coconut source)


_done: _P = _Done(())  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _return(x: T.Any, frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #121 (line in Coconut source)
        """Goes on with a result."""  #121 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #121 (line in Coconut source)
            if _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 0 or _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 2:  #121 (line in Coconut source)
                pass  #121 (line in Coconut source)
            else:  #121 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(frames, frames if not _coconut.isinstance(frames, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #121 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #124 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 0:  #124 (line in Coconut source)
            return end(x)  #124 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #125 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_item_0 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Then)  #125 (line in Coconut source)
            func = _coconut_case_item_0.func  #125 (line in Coconut source)
            _coconut_case_rest_0 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            return machineOf(func(x), _coconut_case_rest_0, end)  #125 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #126 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2:  #126 (line in Coconut source)
            _coconut_case_rest_1 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            return _return(x, _coconut_case_rest_1, end)  #126 (line in Coconut source)


        raise _coconut.NotImplementedError  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('2 x, frames, end', {"x": 'T.Any', "frames": 'T.Any', "end": '_coconut.typing.Callable[[T.Any], _M]', "return": '_M'})  #121 (line in Coconut source)
    def _return(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """Goes on with a result."""  #121 (line in Coconut source)
        while True:  #121 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
            if not _coconut_match_check_0:  #124 (line in Coconut source)
                if not TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #124 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #124 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #124 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1]  #124 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #124 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 0):  #124 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_10  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_0 = True  #124 (line in Coconut source)
                    if _coconut_match_check_0:  #124 (line in Coconut source)
                        x = _coconut_match_set_name_x  #124 (line in Coconut source)
                        end = _coconut_match_set_name_end  #124 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #124 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (), end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

                        return _coconut_tail_call_of(end)(x)  #124 (line in Coconut source)

            if not _coconut_match_check_0:  #125 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #125 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #125 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1]  #125 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #125 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #125 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_11[0]  #125 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #125 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_12  #125 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, _Then):  #125 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Then and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, _Then, '_Then', 1)  #125 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #125 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_14[0]  #125 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                                        _coconut_match_check_0 = True  #125 (line in Coconut source)
                    if _coconut_match_check_0:  #125 (line in Coconut source)
                        x = _coconut_match_set_name_x  #125 (line in Coconut source)
                        func = _coconut_match_set_name_func  #125 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #125 (line in Coconut source)
                        end = _coconut_match_set_name_end  #125 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #125 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (_Then(func), rest), end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

                        return _coconut_tail_call_of(machineOf)(func(x), rest, end)  #125 (line in Coconut source)

            if not _coconut_match_check_0:  #126 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #126 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #126 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[1]  #126 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #126 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2):  #126 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_15[1]  #126 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_16  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                    if _coconut_match_check_0:  #126 (line in Coconut source)
                        x = _coconut_match_set_name_x  #126 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #126 (line in Coconut source)
                        end = _coconut_match_set_name_end  #126 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #126 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (_, rest), end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                        try:  #126 (line in Coconut source)
                            _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #126 (line in Coconut source)
                        except _coconut.NameError:  #126 (line in Coconut source)
                            _coconut_tre_check_0 = False  #126 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #126 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (x, rest, end,), {}  #126 (line in Coconut source)
                            continue  #126 (line in Coconut source)
                        else:  #126 (line in Coconut source)
                            return _coconut_tail_call_of(_return)(x, rest, end)  #126 (line in Coconut source)




            if _coconut_match_check_0 is False:  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _return', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            return None  #121 (line in Coconut source)

    _coconut_recursive_func_1 = _return  #121 (line in Coconut source)



if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _give_up(frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #129 (line in Coconut source)
        """Goes on with the nearest other choice, if there is one."""  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 0 or _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 2:  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(frames, frames if not _coconut.isinstance(frames, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #132 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 0:  #132 (line in Coconut source)
            return Stop()  #132 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #133 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_item_1 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Else)  #133 (line in Coconut source)
            plan = _coconut_case_item_1.plan  #133 (line in Coconut source)
            _coconut_case_rest_2 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            return machineOf(plan, _coconut_case_rest_2, end)  #133 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #134 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2:  #134 (line in Coconut source)
            _coconut_case_rest_3 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            return _give_up(_coconut_case_rest_3, end)  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('1 frames, end', {"frames": 'T.Any', "end": '_coconut.typing.Callable[[T.Any], _M]', "return": '_M'})  #129 (line in Coconut source)
    def _give_up(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """Goes on with the nearest other choice, if there is one."""  #129 (line in Coconut source)
        while True:  #129 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #129 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
            if not _coconut_match_check_1:  #132 (line in Coconut source)
                if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 0):  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
                if _coconut_match_check_1:  #132 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #132 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)

                    return _coconut_tail_call_of(Stop)()  #132 (line in Coconut source)

            if not _coconut_match_check_1:  #133 (line in Coconut source)
                if not TYPE_CHECKING:  #133 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #133 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #133 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0]  #133 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #133 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #133 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #133 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_19  #133 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, _Else):  #133 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Else and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, _Else, '_Else', 1)  #133 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #133 (line in Coconut source)
                                    _coconut_match_set_name_plan = _coconut_match_temp_21[0]  #133 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                        _coconut_match_check_1 = True  #133 (line in Coconut source)
                    if _coconut_match_check_1:  #133 (line in Coconut source)
                        plan = _coconut_match_set_name_plan  #133 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #133 (line in Coconut source)
                        end = _coconut_match_set_name_end  #133 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #133 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_Else(plan), rest), end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                        return _coconut_tail_call_of(machineOf)(plan, rest, end)  #133 (line in Coconut source)

            if not _coconut_match_check_1:  #134 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #134 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0]  #134 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #134 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2):  #134 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_22[1]  #134 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_23  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_1 = True  #134 (line in Coconut source)
                    if _coconut_match_check_1:  #134 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #134 (line in Coconut source)
                        end = _coconut_match_set_name_end  #134 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #134 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, rest), end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)

                        try:  #134 (line in Coconut source)
                            _coconut_tre_check_0 = _give_up is _coconut_recursive_func_2  #134 (line in Coconut source)
                        except _coconut.NameError:  #134 (line in Coconut source)
                            _coconut_tre_check_0 = False  #134 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #134 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (rest, end,), {}  #134 (line in Coconut source)
                            continue  #134 (line in Coconut source)
                        else:  #134 (line in Coconut source)
                            return _coconut_tail_call_of(_give_up)(rest, end)  #134 (line in Coconut source)




            if _coconut_match_check_1 is False:  #129 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _give_up', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
            return None  #129 (line in Coconut source)

    _coconut_recursive_func_2 = _give_up  #129 (line in Coconut source)



_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #137 (line in Coconut source)

def yield_(x: _coconut_typevar_O_2) -> PlanT[T.Any, _coconut_typevar_O_2, Unit]:  #137 (line in Coconut source)
    """
    yield :: o -> Plan k o ()
    -- gives an output
    """  #141 (line in Coconut source)
    return _Yield(x)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #137 (line in Coconut source)


_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def maybeYield(x: Maybe[_coconut_typevar_O_3]) -> PlanT[T.Any, _coconut_typevar_O_3, Unit]:  #145 (line in Coconut source)
    """
    maybeYield :: Maybe o -> Plan k o ()
    -- gives an output, or stops if there isn't one
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(stop, yield_, x)  #150 (line in Coconut source)


#: await :: Category k => Plan (k i) o i
#: -- the next input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeYield)  #145 (line in Coconut source)


await_: PlanT[T.Any, T.Any, T.Any] = _Await(Refl)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


def awaits(request: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #158 (line in Coconut source)
    """
    awaits :: k i -> Plan k o i
    -- what a request, such as a Tee's L or R, gives
    """  #162 (line in Coconut source)
    return _Await(request)  #163 (line in Coconut source)


#: stop :: Plan k o a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaits)  #158 (line in Coconut source)


stop: PlanT[T.Any, T.Any, T.Any] = _Fail()  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def exhaust(action: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #170 (line in Coconut source)
    """
    exhaust :: Monad m => m (Maybe a) -> PlanT k a m ()
    -- the results of an action, until one is Nothing
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_Lift(action), maybeYield), (lambda _: exhaust(action)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exhaust)  #170 (line in Coconut source)


class _Result(_coconut.NamedTuple("_Result", [("x", 'T.Any')])):  #178 (line in Coconut source)
    """What runPlan has at the end of a machine."""  #179 (line in Coconut source)


    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('x',)  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        x: T.Any  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #178 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def runPlan(  #182 (line in Coconut source)
    plan: T.Any,  #183 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #184 (line in Coconut source)
    yielded: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #185 (line in Coconut source)
    awaited: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any, T.Any], T.Any],  #186 (line in Coconut source)
    failed: T.Any  #187 (line in Coconut source)
    ) -> T.Any:  #188 (line in Coconut source)
    """
    runPlan :: PlanT k o Identity a -> (a -> r) -> (o -> r -> r) -> (forall z. (z -> r) -> k z -> r -> r) -> r -> r
    -- a fold of a plan that hasn't got any effects
    """  #192 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def _coconut_where_go_0(m: T.Any) -> T.Any:  #194 (line in Coconut source)
        _coconut_case_match_to_1 = m if (_coconut.isinstance)(m, _Result) else force(m)  #195 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #196 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #196 (line in Coconut source)
            x = _coconut.unmatched  #196 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Result):  #196 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Result and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Result, '_Result', 1)  #196 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #196 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #196 (line in Coconut source)
                _coconut_case_match_check_1 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_1:  #196 (line in Coconut source)
            x = _coconut_match_set_name_x  #196 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
            return _coconut_tail_call_of(done)(x)  #197 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #198 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #198 (line in Coconut source)
                x = _coconut.unmatched  #198 (line in Coconut source)
                rest = _coconut.unmatched  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #198 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #198 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25[0]  #198 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_25[1]  #198 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_case_match_check_1:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #198 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
                return _coconut_tail_call_of(yielded)(x, _coconut_where_go_0(rest))  #199 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #200 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #200 (line in Coconut source)
                _coconut_match_set_name_request = _coconut.unmatched  #200 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut.unmatched  #200 (line in Coconut source)
                func = _coconut.unmatched  #200 (line in Coconut source)
                request = _coconut.unmatched  #200 (line in Coconut source)
                otherwise = _coconut.unmatched  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #200 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                if _coconut_match_temp_26 is not None:  #200 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_26[0]  #200 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_match_temp_26[1]  #200 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_26[2]  #200 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_case_match_check_1:  #200 (line in Coconut source)
                func = _coconut_match_set_name_func  #200 (line in Coconut source)
                request = _coconut_match_set_name_request  #200 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #200 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #200 (line in Coconut source)
                return _coconut_tail_call_of(awaited)(_coconut_base_compose(func, (_coconut_where_go_0, 0, False)), request, _coconut_where_go_0(otherwise))  #201 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #202 (line in Coconut source)
            return failed  #203 (line in Coconut source)


    # Machines from plans:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T})  #194 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(machineOf(plan, (), T.cast(T.Any, _Result)))  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPlan)  #182 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def construct(plan: T.Any) -> MachineT[T.Any, T.Any]:  #209 (line in Coconut source)
    """
    construct :: Monad m => PlanT k o m a -> MachineT m k o
    -- the machine that a plan is for, which stops at the end of it
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(before)(Stop(), plan)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(construct)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def repeatedly(plan: T.Any) -> MachineT[T.Any, T.Any]:  #217 (line in Coconut source)
    """
    repeatedly :: Monad m => PlanT k o m a -> MachineT m k o
    -- the machine that does what a plan says again and again
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan, (), lambda _: repeatedly(plan)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedly)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def unfoldPlan(state: T.Any, plan: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[T.Any, T.Any]:  #225 (line in Coconut source)
    """
    unfoldPlan :: Monad m => s -> (s -> PlanT k o m s) -> MachineT m k o
    -- repeatedly, with a state that each time gives to the next one
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan(state), (), _coconut_complex_partial(unfoldPlan, {1: plan}, 2, ())))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldPlan)  #225 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def before(m: MachineT[T.Any, T.Any], plan: T.Any) -> MachineT[T.Any, T.Any]:  #233 (line in Coconut source)
    """
    before :: Monad m => MachineT m k o -> PlanT k o m a -> MachineT m k o
    -- does what the plan says before the machine
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan, (), const(m)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before)  #233 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def preplan(plan: T.Any) -> MachineT[T.Any, T.Any]:  #241 (line in Coconut source)
    """
    preplan :: Monad m => PlanT k o m (MachineT m k o) -> MachineT m k o
    -- does what the plan says, and then goes on with the machine it results in
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan, (), ident))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preplan)  #241 (line in Coconut source)


def deconstruct(m: MachineT[T.Any, T.Any]) -> PlanT[T.Any, T.Any, T.Any]:  #249 (line in Coconut source)
    """
    deconstruct :: Monad m => MachineT m k (Either a o) -> PlanT k o m a
    -- the plan for a machine, whose result is the first Left that it gives (see
    --  tagDone and finishWith)
    """  #254 (line in Coconut source)
    _coconut_case_match_to_2 = m  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_sentinel  #256 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_case_fact_3 = _coconut.isinstance(_coconut_case_match_to_2, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield))  #256 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_3:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #256 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #256 (line in Coconut source)
            x = _coconut.unmatched  #256 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield))):  #256 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #256 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #256 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #256 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Left, 'Left', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #256 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_2:  #256 (line in Coconut source)
            x = _coconut_match_set_name_x  #256 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #256 (line in Coconut source)
        return _Done(x)  #257 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #258 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #258 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #258 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #258 (line in Coconut source)
                x = _coconut.unmatched  #258 (line in Coconut source)
                rest = _coconut.unmatched  #258 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield))):  #258 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2) if TYPE_CHECKING or _coconut_match_temp_27 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #258 (line in Coconut source)
                if _coconut_match_temp_30 is not None:  #258 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30[0]  #258 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #258 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #258 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #258 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_32[0]  #258 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_case_match_check_2:  #258 (line in Coconut source)
                x = _coconut_match_set_name_x  #258 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #258 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #258 (line in Coconut source)
            return _Bind(_Yield(x), lambda _: deconstruct(rest))  #259 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #260 (line in Coconut source)
                _coconut_match_set_name_other = _coconut.unmatched  #260 (line in Coconut source)
                other = _coconut.unmatched  #260 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield))):  #260 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2) if TYPE_CHECKING or _coconut_match_temp_27 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #260 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #260 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_33[0]  #260 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #260 (line in Coconut source)
            if _coconut_case_match_check_2:  #260 (line in Coconut source)
                other = _coconut_match_set_name_other  #260 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #260 (line in Coconut source)
            raise TypeError(  #261 (line in Coconut source)
                f"deconstruct needs a machine of Lefts and Rights, but this gave {other!r}")  #262 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #264 (line in Coconut source)
        if TYPE_CHECKING:  #264 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #264 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #264 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #264 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #264 (line in Coconut source)
            func = _coconut.unmatched  #264 (line in Coconut source)
            request = _coconut.unmatched  #264 (line in Coconut source)
            otherwise = _coconut.unmatched  #264 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #264 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_2, Await, 'Await', 3)  # type: _coconut_matched_fields  #264 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #264 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_34[0]  #264 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_34[1]  #264 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_34[2]  #264 (line in Coconut source)
                _coconut_case_match_check_2 = True  #264 (line in Coconut source)
        if _coconut_case_match_check_2:  #264 (line in Coconut source)
            func = _coconut_match_set_name_func  #264 (line in Coconut source)
            request = _coconut_match_set_name_request  #264 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #264 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #264 (line in Coconut source)
            return _Bind(_Alt(_Bind(_Await(request), _coconut_base_compose(Just, (_Done, 0, False))), _Done(nothing)), _coconut_lambda_partial(maybe,  #265 (line in Coconut source)
                _Bind(_done, lambda _: deconstruct(otherwise)), _coconut_base_compose(func, (deconstruct, 0, False))))  #266 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #268 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #268 (line in Coconut source)
            get = _coconut.unmatched  #268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Later if TYPE_CHECKING or _coconut_type(Later) is _coconut_type else _coconut_checkable(Later)):  #268 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, Later, 'Later', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #268 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_35[0]  #268 (line in Coconut source)
                _coconut_case_match_check_2 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_2:  #268 (line in Coconut source)
            get = _coconut_match_set_name_get  #268 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #268 (line in Coconut source)
            return _Bind(_done, lambda _: deconstruct(get()))  #269 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #270 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #270 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #270 (line in Coconut source)
            action = _coconut.unmatched  #270 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #270 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_2, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #270 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_36[0]  #270 (line in Coconut source)
                _coconut_case_match_check_2 = True  #270 (line in Coconut source)
        if _coconut_case_match_check_2:  #270 (line in Coconut source)
            action = _coconut_match_set_name_action  #270 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #270 (line in Coconut source)
            return _Bind(_Lift(action), deconstruct)  #271 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #272 (line in Coconut source)
        return _Fail()  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deconstruct)  #249 (line in Coconut source)


__all__ = [  #276 (line in Coconut source)
    "repeatedly",  #277 (line in Coconut source)
    "PlanT",  #278 (line in Coconut source)
    "machineOf",  #279 (line in Coconut source)
    "yield_",  #280 (line in Coconut source)
    "maybeYield",  #281 (line in Coconut source)
    "await_",  #282 (line in Coconut source)
    "awaits",  #283 (line in Coconut source)
    "stop",  #284 (line in Coconut source)
    "exhaust",  #285 (line in Coconut source)
    "runPlan",  #286 (line in Coconut source)
    "construct",  #287 (line in Coconut source)
    "unfoldPlan",  #288 (line in Coconut source)
    "before",  #289 (line in Coconut source)
    "preplan",  #290 (line in Coconut source)
    "deconstruct",  #291 (line in Coconut source)
    "Plan"]  #292 (line in Coconut source)
