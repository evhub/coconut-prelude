#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae63e166

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Control/Reaper.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Reaper (from the auto-update package): a workload, such as a list of
connections to close when they've been idle for too long, that a thread goes
through every once in a while, for as long as there's anything in it.

    settings = ReaperSettings(mkListAction(closeIfIdle), reaperDelay=5000000)
    # closeIfIdle returns nothing, or Just what to keep, for each item

    @do
    async def serve() -> IO[Unit]:
        reaper = await mkReaper(settings)
        return forever(accept `bind` reaper.reaperAdd)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.foldable import mapM  #19 (line in Coconut source)
from prelude.base.foldable import mapM_  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #22 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #22 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #22 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #22 (line in Coconut source)
from prelude.Control.Exception import mask_  #23 (line in Coconut source)
from prelude.Data.IORef import IORef  #24 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #24 (line in Coconut source)
from prelude.Data.IORef import readIORef  #24 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #24 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #25 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #25 (line in Coconut source)


def _cons(item: T.Any, workload: T.Any) -> T.Any:  #28 (line in Coconut source)
    return [item, *workload]  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #28 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_ReaperSettings(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_W_0], IO[_coconut.typing.Callable[[_coconut_typevar_W_0], _coconut_typevar_W_0]]]', 'int', '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_W_0], T.Any]', '_coconut.typing.Callable[[_coconut_typevar_W_0], bool]', 'T.Any', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_I_0]):  #31 (line in Coconut source)
        __match_args__ = ('reaperAction', 'reaperDelay', 'reaperCons', 'reaperNull', 'reaperEmpty', 'reaperThreadName')  #31 (line in Coconut source)
        def __new__(cls,  #31 (line in Coconut source)
            reaperAction: '_coconut.typing.Callable[[_coconut_typevar_W_0], IO[_coconut.typing.Callable[[_coconut_typevar_W_0], _coconut_typevar_W_0]]]',  #32 (line in Coconut source)
            reaperDelay: 'int',  #33 (line in Coconut source)
            reaperCons: '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_W_0], T.Any]',  #34 (line in Coconut source)
            reaperNull: '_coconut.typing.Callable[[_coconut_typevar_W_0], bool]',  #35 (line in Coconut source)
            reaperEmpty: 'T.Any',  #36 (line in Coconut source)
            reaperThreadName: 'str'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def reaperAction(self) -> '_coconut.typing.Callable[[_coconut_typevar_W_0], IO[_coconut.typing.Callable[[_coconut_typevar_W_0], _coconut_typevar_W_0]]]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def reaperDelay(self) -> 'int':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def reaperCons(self) -> '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_W_0], T.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def reaperNull(self) -> '_coconut.typing.Callable[[_coconut_typevar_W_0], bool]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def reaperEmpty(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def reaperThreadName(self) -> 'str':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_ReaperSettings(_coconut.NamedTuple("ReaperSettings", [("reaperAction", '_coconut.typing.Callable[[_coconut_typevar_W_0], IO[_coconut.typing.Callable[[_coconut_typevar_W_0], _coconut_typevar_W_0]]]'), ("reaperDelay", 'int'), ("reaperCons", '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_W_0], T.Any]'), ("reaperNull", '_coconut.typing.Callable[[_coconut_typevar_W_0], bool]'), ("reaperEmpty", 'T.Any'), ("reaperThreadName", 'str')]), _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_I_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class ReaperSettings(_coconut_data_fields_ReaperSettings[_coconut_typevar_W_0, _coconut_typevar_I_0], _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_I_0]):  #31 (line in Coconut source)
    """
    data ReaperSettings workload item = ReaperSettings
        { reaperAction :: workload -> IO (workload -> workload)
          -- does the work, and says how to add what's left to what has been added since
        , reaperDelay :: Int  -- microseconds between that
        , reaperCons :: item -> workload -> workload
        , reaperNull :: workload -> Bool
        , reaperEmpty :: workload
        , reaperThreadName :: String
        }
    """  #49 (line in Coconut source)


    #: defaultReaperSettings :: ReaperSettings [item] item
    #: -- leaves everything there
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('reaperAction', 'reaperDelay', 'reaperCons', 'reaperNull', 'reaperEmpty', 'reaperThreadName')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        reaperAction: _coconut.typing.Callable[[_coconut_typevar_W_0], IO[_coconut.typing.Callable[[_coconut_typevar_W_0], _coconut_typevar_W_0]]]  #31 (line in Coconut source)
        reaperDelay: int  #31 (line in Coconut source)
        reaperCons: _coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_W_0], T.Any]  #31 (line in Coconut source)
        reaperNull: _coconut.typing.Callable[[_coconut_typevar_W_0], bool]  #31 (line in Coconut source)
        reaperEmpty: T.Any  #31 (line in Coconut source)
        reaperThreadName: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reaperAction, reaperDelay, reaperCons, reaperNull, reaperEmpty, reaperThreadName,) = _coconut.data_field_getters(6)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls,  #31 (line in Coconut source)
        reaperAction: _coconut.typing.Callable[[_coconut_typevar_W_0], IO[_coconut.typing.Callable[[_coconut_typevar_W_0], _coconut_typevar_W_0]]],  #32 (line in Coconut source)
        reaperDelay: int=30000000,  #33 (line in Coconut source)
        reaperCons: _coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_W_0], T.Any]=_cons,  #34 (line in Coconut source)
        reaperNull: _coconut.typing.Callable[[_coconut_typevar_W_0], bool]=(_coconut.operator.not_),  #35 (line in Coconut source)
        reaperEmpty: T.Any=(),  #36 (line in Coconut source)
        reaperThreadName: str="Reaper"):  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (reaperAction, reaperDelay, reaperCons, reaperNull, reaperEmpty, reaperThreadName))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #31 (line in Coconut source)
        _field_defaults = {"reaperDelay": __new__.__defaults__[0], "reaperCons": __new__.__defaults__[1], "reaperNull": __new__.__defaults__[2], "reaperEmpty": __new__.__defaults__[3], "reaperThreadName": __new__.__defaults__[4]}  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reaperAction', 'reaperDelay', 'reaperCons', 'reaperNull', 'reaperEmpty', 'reaperThreadName'))  #31 (line in Coconut source)

defaultReaperSettings: ReaperSettings[T.Any, T.Any] = ReaperSettings(  #54 (line in Coconut source)
    lambda kept: IO.__pure__(lambda added: [*kept, *added]))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_Reaper(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_I_1], IO[Unit]]', 'IO[_coconut_typevar_W_1]', '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_W_1], _coconut_typevar_W_1]], IO[_coconut_typevar_W_1]]', 'IO[_coconut_typevar_W_1]', 'IO[Unit]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_1, _coconut_typevar_I_1]):  #59 (line in Coconut source)
        __match_args__ = ('reaperAdd', 'reaperRead', 'reaperModify', 'reaperStop', 'reaperKill')  #59 (line in Coconut source)
        def __new__(cls,  #59 (line in Coconut source)
            reaperAdd: '_coconut.typing.Callable[[_coconut_typevar_I_1], IO[Unit]]',  #60 (line in Coconut source)
            reaperRead: 'IO[_coconut_typevar_W_1]',  #61 (line in Coconut source)
            reaperModify: '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_W_1], _coconut_typevar_W_1]], IO[_coconut_typevar_W_1]]',  #62 (line in Coconut source)
            reaperStop: 'IO[_coconut_typevar_W_1]',  #63 (line in Coconut source)
            reaperKill: 'IO[Unit]'):  #64 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def reaperAdd(self) -> '_coconut.typing.Callable[[_coconut_typevar_I_1], IO[Unit]]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def reaperRead(self) -> 'IO[_coconut_typevar_W_1]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def reaperModify(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_W_1], _coconut_typevar_W_1]], IO[_coconut_typevar_W_1]]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def reaperStop(self) -> 'IO[_coconut_typevar_W_1]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def reaperKill(self) -> 'IO[Unit]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_Reaper(_coconut.NamedTuple("Reaper", [("reaperAdd", '_coconut.typing.Callable[[_coconut_typevar_I_1], IO[Unit]]'), ("reaperRead", 'IO[_coconut_typevar_W_1]'), ("reaperModify", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_W_1], _coconut_typevar_W_1]], IO[_coconut_typevar_W_1]]'), ("reaperStop", 'IO[_coconut_typevar_W_1]'), ("reaperKill", 'IO[Unit]')]), _coconut.typing.Generic[_coconut_typevar_W_1, _coconut_typevar_I_1]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class Reaper(_coconut_data_fields_Reaper[_coconut_typevar_W_1, _coconut_typevar_I_1], _coconut.typing.Generic[_coconut_typevar_W_1, _coconut_typevar_I_1]):  #59 (line in Coconut source)
    """
    data Reaper workload item = Reaper
        { reaperAdd :: item -> IO ()
        , reaperRead :: IO workload
        , reaperModify :: (workload -> workload) -> IO workload  -- returns the new one
        , reaperStop :: IO workload  -- leaves nothing for the thread, and returns what there was
        , reaperKill :: IO ()  -- stops the thread
        }
    """  #74 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('reaperAdd', 'reaperRead', 'reaperModify', 'reaperStop', 'reaperKill')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        reaperAdd: _coconut.typing.Callable[[_coconut_typevar_I_1], IO[Unit]]  #59 (line in Coconut source)
        reaperRead: IO[_coconut_typevar_W_1]  #59 (line in Coconut source)
        reaperModify: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_W_1], _coconut_typevar_W_1]], IO[_coconut_typevar_W_1]]  #59 (line in Coconut source)
        reaperStop: IO[_coconut_typevar_W_1]  #59 (line in Coconut source)
        reaperKill: IO[Unit]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reaperAdd, reaperRead, reaperModify, reaperStop, reaperKill,) = _coconut.data_field_getters(5)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reaperAdd', 'reaperRead', 'reaperModify', 'reaperStop', 'reaperKill'))  #59 (line in Coconut source)

_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def mkReaper(settings: ReaperSettings[_coconut_typevar_W_2, _coconut_typevar_I_2]) -> IO[Reaper[_coconut_typevar_W_2, _coconut_typevar_I_2]]:  #77 (line in Coconut source)
    """
    mkReaper :: ReaperSettings workload item -> IO (Reaper workload item)
    """  #80 (line in Coconut source)
    # (the workload is nothing if there's no thread)
    return _coconut_tail_call_of((bind))(newIORef(nothing),  #82 (line in Coconut source)
        (lambda state: fmap(_coconut_partial(_reaper, settings, state), newIORef(nothing))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkReaper)  #77 (line in Coconut source)


def _reaper(  #87 (line in Coconut source)
    settings: ReaperSettings[T.Any, T.Any],  #88 (line in Coconut source)
    state: IORef[Maybe[T.Any]],  #89 (line in Coconut source)
    thread: IORef[Maybe[ThreadId]]  #90 (line in Coconut source)
    ) -> Reaper[T.Any, T.Any]:  #91 (line in Coconut source)
    _coconut_where_workload_of_0 = _coconut_partial(fromMaybe, settings.reaperEmpty)  #92 (line in Coconut source)

    @_coconut_tco  #94 (line in Coconut source)
    def _coconut_where_add_0(item: T.Any) -> IO[Unit]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(mask_)(  #95 (line in Coconut source)
            (bind)  #100 (line in Coconut source)
            (atomicModifyIORef(state, lambda before: (  #95 (line in Coconut source)
            Just(settings.reaperCons(item, _coconut_where_workload_of_0(before))),  #96 (line in Coconut source)
            IO.__pure__(()) if (isinstance)(before, Just) else (bind)(forkIO(_coconut_where_reaping_0),  #97 (line in Coconut source)
                (lambda tid: writeIORef(thread, Just(tid)))))),  #98 (line in Coconut source)
            ident))  #100 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_add_0, None, lambda: {"T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit})  #94 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def _coconut_where_modify_0(func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[T.Any]:  #102 (line in Coconut source)
        return _coconut_tail_call_of((bind))(atomicModifyIORef(state, lambda before: (fmap(func, before), before)),  #103 (line in Coconut source)
            (lambda before: IO.__pure__(_coconut_where_workload_of_0(fmap(func, before)))))  #104 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_modify_0, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "IO": lambda: IO})  #102 (line in Coconut source)


    _coconut_where_stop_0 = atomicModifyIORef(  #107 (line in Coconut source)
        state,  #108 (line in Coconut source)
        lambda before: (fmap(const(settings.reaperEmpty), before), _coconut_where_workload_of_0(before)))  #109 (line in Coconut source)
    _coconut_where_kill_0 = (bind)(readIORef(thread), _coconut_partial(mapM_, killThread))  #111 (line in Coconut source)

    @do  #113 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #114 (line in Coconut source)
    async def _coconut_where_reap_0() -> IO[Unit]:  #114 (line in Coconut source)
        await threadDelay(settings.reaperDelay)  #115 (line in Coconut source)
        merge = await (await fmap(settings.reaperAction, _coconut_where_stop_0))  #116 (line in Coconut source)
        ended = await atomicModifyIORef(  #117 (line in Coconut source)
            state, lambda before: _merged(settings, merge(_coconut_where_workload_of_0(before))))  #118 (line in Coconut source)
        return writeIORef(thread, nothing) if ended else _coconut_where_reap_0()  #120 (line in Coconut source)


    _coconut_where_reaping_0 = _coconut_where_reap_0()  #122 (line in Coconut source)


    return Reaper(_coconut_where_add_0, fmap(_coconut_where_workload_of_0, readIORef(state)), _coconut_where_modify_0, _coconut_where_stop_0, _coconut_where_kill_0)  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reaper)  #87 (line in Coconut source)


def _merged(  #125 (line in Coconut source)
    settings: ReaperSettings[T.Any, T.Any],  #126 (line in Coconut source)
    workload: T.Any) -> (  #127 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[T.Any], bool]):  #128 (line in Coconut source)
    return (nothing, True) if settings.reaperNull(workload) else (Just(workload), False)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #125 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #132 (line in Coconut source)

def mkListAction(func: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[Maybe[_coconut_typevar_B_0]]]) -> (_coconut.typing.Callable[[_coconut.typing.Iterable[_coconut_typevar_A_0]], IO[_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.List[_coconut_typevar_B_0]]]]):  #132 (line in Coconut source)
    """
    mkListAction :: (item -> IO (Maybe item')) -> [item] -> IO ([item'] -> [item'])
    -- a reaperAction that does something with each item, and keeps what it returns
    """  #136 (line in Coconut source)
    return lambda items: fmap(_adding_to, mapM(func, list(items)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkListAction)  #132 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #140 (line in Coconut source)

def _adding_to(results: _coconut.typing.Iterable[Maybe[_coconut_typevar_A_1]]) -> (_coconut.typing.Callable[[T.List[_coconut_typevar_A_1]], T.List[_coconut_typevar_A_1]]):  #140 (line in Coconut source)
    kept = list(catMaybes(results))  #141 (line in Coconut source)
    return lambda added: [*kept, *added]  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adding_to)  #140 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "ReaperSettings",  #146 (line in Coconut source)
    "Reaper",  #147 (line in Coconut source)
    "mkReaper",  #148 (line in Coconut source)
    "mkListAction"]  #149 (line in Coconut source)
