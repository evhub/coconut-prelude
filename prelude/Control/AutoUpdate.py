#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94074a35

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Control/AutoUpdate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.AutoUpdate (the auto-update package): something that's needed often,
such as the time, but only has to be computed once in a while.

    @do
    async def main() -> IO[Unit]:
        getTime = await mkAutoUpdate(UpdateSettings(getCurrentTime))    # at most once a second
        return forever(getTime `bind` print)

Haskell's version updates the value in a thread of its own. This one does it
when the value is asked for, if it's old by then, so there's never a thread
that isn't needed (updateSpawnThreshold and updateThreadName are there for
the sake of its interface, but change nothing).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
import time as _time  #17 (line in Coconut source)

from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_UpdateSettings(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]', 'int', 'int', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('updateAction', 'updateFreq', 'updateSpawnThreshold', 'updateThreadName')  #25 (line in Coconut source)
        def __new__(cls,  #25 (line in Coconut source)
            updateAction: 'IO[_coconut_typevar_A_0]',  #26 (line in Coconut source)
            updateFreq: 'int',  #27 (line in Coconut source)
            updateSpawnThreshold: 'int',  #28 (line in Coconut source)
            updateThreadName: 'str'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def updateAction(self) -> 'IO[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def updateFreq(self) -> 'int':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def updateSpawnThreshold(self) -> 'int':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def updateThreadName(self) -> 'str':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_UpdateSettings(_coconut.NamedTuple("UpdateSettings", [("updateAction", 'IO[_coconut_typevar_A_0]'), ("updateFreq", 'int'), ("updateSpawnThreshold", 'int'), ("updateThreadName", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class UpdateSettings(_coconut_data_fields_UpdateSettings[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data UpdateSettings a = UpdateSettings
        { updateFreq :: Int  -- microseconds between updates
        , updateSpawnThreshold :: Int
        , updateAction :: IO a
        , updateThreadName :: String
        }
    """  #38 (line in Coconut source)


    #: defaultUpdateSettings :: UpdateSettings ()
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('updateAction', 'updateFreq', 'updateSpawnThreshold', 'updateThreadName')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        updateAction: IO[_coconut_typevar_A_0]  #25 (line in Coconut source)
        updateFreq: int  #25 (line in Coconut source)
        updateSpawnThreshold: int  #25 (line in Coconut source)
        updateThreadName: str  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (updateAction, updateFreq, updateSpawnThreshold, updateThreadName,) = _coconut.data_field_getters(4)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    def __new__(cls,  #25 (line in Coconut source)
        updateAction: IO[_coconut_typevar_A_0],  #26 (line in Coconut source)
        updateFreq: int=1000000,  #27 (line in Coconut source)
        updateSpawnThreshold: int=3,  #28 (line in Coconut source)
        updateThreadName: str="AutoUpdate"):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (updateAction, updateFreq, updateSpawnThreshold, updateThreadName))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #25 (line in Coconut source)
        _field_defaults = {"updateFreq": __new__.__defaults__[0], "updateSpawnThreshold": __new__.__defaults__[1], "updateThreadName": __new__.__defaults__[2]}  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('updateAction', 'updateFreq', 'updateSpawnThreshold', 'updateThreadName'))  #25 (line in Coconut source)

defaultUpdateSettings: UpdateSettings[Unit] = UpdateSettings(IO.__pure__(()))  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def mkAutoUpdate(settings: UpdateSettings[_coconut_typevar_A_1]) -> IO[IO[_coconut_typevar_A_1]]:  #45 (line in Coconut source)
    """
    mkAutoUpdate :: UpdateSettings a -> IO (IO a)
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(mkAutoUpdateWithModify)(settings, lambda _: settings.updateAction)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAutoUpdate)  #45 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def mkAutoUpdateWithModify(  #52 (line in Coconut source)
    settings: UpdateSettings[_coconut_typevar_A_2],  #53 (line in Coconut source)
    modify: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[_coconut_typevar_A_2]]  #54 (line in Coconut source)
    ) -> IO[IO[_coconut_typevar_A_2]]:  #55 (line in Coconut source)
    """
    mkAutoUpdateWithModify :: UpdateSettings a -> (a -> IO a) -> IO (IO a)
    -- after the first time, it's made from what it was
    """  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _coconut_where_updated_0(action: IO[_coconut_typevar_A_2]) -> IO[T.Any]:  #61 (line in Coconut source)
        return _coconut_tail_call_of((bind))(action, (lambda value: IO(lambda: (Just((value, _time.monotonic())), value))))  #62 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_updated_0, None, lambda: {"IO": lambda: IO, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "T": lambda: T})  #61 (line in Coconut source)


    if TYPE_CHECKING:  #64 (line in Coconut source)
        @_coconut_tco  #64 (line in Coconut source)
        def _coconut_where_current_0(state: Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_2, float])]) -> IO[T.Any]:  #64 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
            if _coconut.isinstance(state, Just) and _coconut.bool():  #67 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(state))[0]  #67 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #66 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 2  #66 (line in Coconut source)
                _coconut_case_value_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
                since = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
                _coconut_case_state_0 = state  #67 (line in Coconut source)
                if (_time.monotonic() - since) * 1000000 < settings.updateFreq:  #68 (line in Coconut source)
                    return IO.__pure__((_coconut_case_state_0, _coconut_case_value_0))  #70 (line in Coconut source)
            if _coconut.isinstance(state, Just) and _coconut.bool():  #71 (line in Coconut source)
                _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(state))[0]  #71 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #71 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_1) == 2  #71 (line in Coconut source)
                _coconut_case_value_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
                return _coconut_where_updated_0(modify(_coconut_case_value_1))  #71 (line in Coconut source)
            return _coconut_where_updated_0(settings.updateAction)  #72 (line in Coconut source)


    else:  #64 (line in Coconut source)
        @_coconut_tco  #64 (line in Coconut source)
        @_coconut_match_params('0 state', {"state": 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_2, float])]', "return": 'IO[T.Any]'}, closure={"Maybe": lambda: Maybe, "_coconut": lambda: _coconut, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "float": lambda: float, "IO": lambda: IO, "T": lambda: T})  #64 (line in Coconut source)
        def _coconut_where_current_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(  #66 (line in Coconut source)
                        Just) is _coconut_type else _coconut_checkable(Just)):  #67 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_0  #66 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #66 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #66 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #66 (line in Coconut source)
                                _coconut_match_set_name_value = _coconut_match_temp_2[0]  #66 (line in Coconut source)
                                _coconut_match_set_name_since = _coconut_match_temp_2[1]  #66 (line in Coconut source)
                                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                    _coconut_match_check_0 = True  #66 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #66 (line in Coconut source)
                            _coconut_match_check_0 = None  #66 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    state = _coconut_match_set_name_state  #66 (line in Coconut source)
                    value = _coconut_match_set_name_value  #66 (line in Coconut source)
                    since = _coconut_match_set_name_since  #66 (line in Coconut source)
                    if (_time.monotonic() - since) * 1000000 < settings.updateFreq:  #68 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #66 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((value, since)) as state, if (_time.monotonic() - since) * 1000000 < settings.updateFreq)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)

                        return _coconut_tail_call_of(IO.__pure__)((state, value))  #70 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut_match_check_0 = False  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #71 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #71 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #71 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #71 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #71 (line in Coconut source)
                                _coconut_match_set_name_value = _coconut_match_temp_5[0]  #71 (line in Coconut source)
                                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                    _coconut_match_check_0 = True  #71 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #71 (line in Coconut source)
                            _coconut_match_check_0 = None  #71 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    value = _coconut_match_set_name_value  #71 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #71 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((value, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)

                    return _coconut_tail_call_of(_coconut_where_updated_0)(modify(value))  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)

                    return _coconut_tail_call_of(_coconut_where_updated_0)(settings.updateAction)  #72 (line in Coconut source)



            if not _coconut_match_check_0:  #64 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def current', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #64 (line in Coconut source)




    return _coconut_tail_call_of(fmap)(lambda state: modifyMVar(state, _coconut_where_current_0), newMVar(nothing))  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAutoUpdateWithModify)  #52 (line in Coconut source)


__all__ = [  #75 (line in Coconut source)
    "UpdateSettings",  #76 (line in Coconut source)
    "defaultUpdateSettings",  #77 (line in Coconut source)
    "mkAutoUpdate",  #78 (line in Coconut source)
    "mkAutoUpdateWithModify"]  #79 (line in Coconut source)
