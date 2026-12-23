#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7810ec8f

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Development/Shake/Database.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Database: running builds more than once without loading what
they know again, for something that keeps running.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #12 (line in Coconut source)
from prelude.Control.Exception import finally_  #13 (line in Coconut source)
from prelude.Control.Exception import mask  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Data.IORef import IORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #14 (line in Coconut source)
from prelude.Data.Traversable import mapM  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #16 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorStructured  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import RunState  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import closeState  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import errorsOf  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import liveFiles  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import openState  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import profileState  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import resetState  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import runState  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import shakeRunAfter  #20 (line in Coconut source)


class _coconut_union__Use(_coconut.union_base):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Closed], _coconut.typing.Type[_Using], _coconut.typing.Type[_Open]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Use]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('_Closed', '_Using', '_Open')  #33 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Use'))(_coconut_union__Use)  #33 (line in Coconut source)
class _Closed(_coconut_union__Use, _coconut.collections.namedtuple("_Closed", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class _Using(_coconut_union__Use, _coconut.typing.NamedTuple("_Using", [("what", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('what',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        what: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what',))  #35 (line in Coconut source)
class _Open(_coconut_union__Use, _coconut.typing.NamedTuple("_Open", [("one_shot", 'bool'), ("used", 'bool')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('one_shot', 'used')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        one_shot: bool  #36 (line in Coconut source)
        used: bool  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (one_shot, used,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('one_shot', 'used'))  #36 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    _Use = _Closed | _Using | _Open  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union__Use.__union_variants__ = (_Closed, _Using, _Open)  #33 (line in Coconut source)
    _coconut_union__Use.__union__ = _coconut_union__Use  #33 (line in Coconut source)
    _Use = _coconut_union__Use  #33 (line in Coconut source)

class ShakeDatabase(_coconut.typing.NamedTuple("ShakeDatabase", [("use", 'MVar[_Use]'), ("state", 'RunState')])):  #39 (line in Coconut source)
    """
    data ShakeDatabase
    -- an open database, and the rules for it, which only one thing can use at
    --  a time
    """  #44 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('use', 'state')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        use: MVar[_Use]  #39 (line in Coconut source)
        state: RunState  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (use, state,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    def __repr__(self) -> str:  #45 (line in Coconut source)
        return "<ShakeDatabase>"  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('use', 'state'))  #45 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def _start_using(name: str, use: _Use) -> IO[(_coconut.typing.Tuple[_Use, _Open])]:  #48 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('0 name, use', {"name": 'str', "use": '_Use', "return": 'IO[(_coconut.typing.Tuple[_Use, _Open])]'})  #49 (line in Coconut source)
    def _start_using(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #48 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_sentinel  #50 (line in Coconut source)
                name = _coconut_sentinel  #50 (line in Coconut source)
                what = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Using):  #50 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Using and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Using, '_Using', 1)  #50 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_what = _coconut_match_temp_1[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                name = _coconut_match_set_name_name  #50 (line in Coconut source)
                what = _coconut_match_set_name_what  #50 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(errorStructured(f"Error when calling {name}, currently running", [("Existing call", Just(what)),], ""))  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #52 (line in Coconut source)
                name = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Closed):  #52 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Closed and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _Closed, '_Closed', 0)  #52 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                name = _coconut_match_set_name_name  #52 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(errorStructured(f"Error when calling {name}, already closed", [], ""))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #53 (line in Coconut source)
                name = _coconut_sentinel  #53 (line in Coconut source)
                use = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("use" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #53 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("use")  #53 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_4  #53 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_5  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                name = _coconut_match_set_name_name  #53 (line in Coconut source)
                use = _coconut_match_set_name_use  #53 (line in Coconut source)

                return _coconut_tail_call_of(pure)((_Using(name), use))  #53 (line in Coconut source)



        if _coconut_match_check_0 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start_using:', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def _with_open(use: MVar[_Use], name: str, after: _coconut.typing.Callable[[_Open], _Open], act: _coconut.typing.Callable[[_Open], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #56 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(modifyMVar(use, _coconut_partial(_start_using, name)),  #57 (line in Coconut source)
        (lambda opened: (finally_)(restore(act(opened)), swapMVar(use, after(opened))))))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_open)  #56 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def shakeOpenDatabase(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[(_coconut.typing.Tuple[IO[ShakeDatabase], IO[Unit]])]:  #62 (line in Coconut source)
    """
    shakeOpenDatabase :: ShakeOptions -> Rules () -> IO (IO ShakeDatabase, IO ())
    -- how to open a database, and how to close it (see shakeWithDatabase)
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMVar(_Open(False, False)), (lambda use: (fmap)(lambda state: (  #67 (line in Coconut source)
        _with_open(use, "shakeOpenDatabase", ident, lambda _: (bind)(openState(opts, rules),  #68 (line in Coconut source)
            (lambda opened: (fmap)(lambda _: ShakeDatabase(use, opened), writeIORef(state, Just(opened)))))),  #69 (line in Coconut source)
        modifyMVar(use, _coconut_partial(_close, state))),  #71 (line in Coconut source)
        newIORef(nothing))))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeOpenDatabase)  #62 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _close(state: IORef[Maybe[RunState]], use: _Use) -> IO[(_coconut.typing.Tuple[_Use, Unit])]:  #75 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('2 state, use', {"state": 'IORef[Maybe[RunState]]', "use": '_Use', "return": 'IO[(_coconut.typing.Tuple[_Use, Unit])]'})  #76 (line in Coconut source)
    def _close(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #75 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_sentinel  #77 (line in Coconut source)
                what = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Using):  #77 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Using and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Using, '_Using', 1)  #77 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_what = _coconut_match_temp_7[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                what = _coconut_match_set_name_what  #77 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(errorStructured(  #77 (line in Coconut source)
                    "Error when calling shakeOpenDatabase close function, currently running", [("Existing call", Just(what)),], ""))  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #80 (line in Coconut source)
                state = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                state = _coconut_match_set_name_state  #80 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #80 (line in Coconut source)
                    lambda done: (_Closed(), done),  #81 (line in Coconut source)
                    (seqM)((bind)(readIORef(state), _coconut_partial(mapM_, closeState)), writeIORef(state, nothing)))  #80 (line in Coconut source)



        if _coconut_match_check_1 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _close:', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def shakeWithDatabase(opts: ShakeOptions, rules: Rules[T.Any], act: _coconut.typing.Callable[[ShakeDatabase], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #85 (line in Coconut source)
    """
    shakeWithDatabase :: ShakeOptions -> Rules () -> (ShakeDatabase -> IO a) -> IO a
    """  #88 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((finally_)(opened.__bind__(act), close)) for [opened, close] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        @_coconut_tco  #89 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #89 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
            _coconut_match_check_2 = False  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_set_name_opened = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_sentinel  #89 (line in Coconut source)
                opened = _coconut_sentinel  #89 (line in Coconut source)
                close = _coconut_sentinel  #89 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #89 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #89 (line in Coconut source)
                    _coconut_match_set_name_opened = _coconut_match_temp_8[0]  #89 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_8[1]  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_2 = True  #89 (line in Coconut source)
            if _coconut_match_check_2:  #89 (line in Coconut source)
                opened = _coconut_match_set_name_opened  #89 (line in Coconut source)
                close = _coconut_match_set_name_close  #89 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #89 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'shakeOpenDatabase(opts, rules).__bind__(def ((opened, close)) => opened.__bind__(act) `finally_` close)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
            if _coconut_match_check_2 is False:  #89 (line in Coconut source)
                raise _coconut_FunctionMatchError('shakeOpenDatabase(opts, rules).__bind__(def ((opened, close)) => opened.__bind__(act) `finally_` close)', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)
            return _coconut_tail_call_of((finally_))(opened.__bind__(act), close)  #89 (line in Coconut source)

    return _coconut_tail_call_of(shakeOpenDatabase(opts, rules).__bind__)(((lambda _coconut_lambda_arg_0: ([((finally_)(opened.__bind__(act), close)) for [opened, close] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeWithDatabase)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def shakeOneShotDatabase(db: ShakeDatabase) -> IO[Unit]:  #92 (line in Coconut source)
    """
    shakeOneShotDatabase :: ShakeDatabase -> IO ()
    -- says that it will only run once more, which can use less memory
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_with_open)(db.use, "shakeOneShotDatabase", ((lambda _coconut_obj: _coconut_obj._replace(one_shot=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", one_shot=True)), lambda _: pure(()))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeOneShotDatabase)  #92 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def shakeRunDatabase(db: ShakeDatabase, actions: _coconut.typing.Sequence[Action[_coconut_typevar_A_2]]) -> IO[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_2], T.List[IO[T.Any]]])]:  #100 (line in Coconut source)
    """
    shakeRunDatabase :: ShakeDatabase -> [Action a] -> IO ([a], [IO ()])
    -- runs the rules' actions and these, and gives their results and what's
    --  left to do afterwards, with shakeRunAfter
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_with_open)(db.use, "shakeRunDatabase", ((lambda _coconut_obj: _coconut_obj._replace(used=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", used=True)), lambda use:  #106 (line in Coconut source)
        (bind)(  #110 (line in Coconut source)
        (seqM)(_reset_used(db.state, use), mapM(  #106 (line in Coconut source)
        lambda _: newIORef(None), list(actions))),  #107 (line in Coconut source)
        (lambda refs: ((bind)(  #108 (line in Coconut source)
        runState(db.state, use.one_shot, list(map(_keep_result, actions, refs))),  #109 (line in Coconut source)
        (lambda after: (fmap)(lambda results: (results, after), mapM(readIORef, refs))))))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeRunDatabase)  #100 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _keep_result(act: Action[T.Any], ref: IORef[T.Any]) -> Action[Unit]:  #114 (line in Coconut source)
    return _coconut_tail_call_of((bind))(act, (lambda x: liftAction(writeIORef(ref, x))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_result)  #114 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def _reset_used(state: RunState, use: _Open) -> IO[Unit]:  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('2 state, use', {"state": 'RunState', "use": '_Open', "return": 'IO[Unit]'})  #119 (line in Coconut source)
    def _reset_used(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #118 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_3:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Open):  #120 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Open and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, _Open, '_Open', 2)  #120 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[1] is False):  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_3 = True  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
            if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Open):  #121 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Open and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, _Open, '_Open', 2)  #121 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] is True):  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_3 = True  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(errorStructured(  #121 (line in Coconut source)
                    "Error when calling shakeRunDatabase twice, after calling shakeOneShotDatabase", [], ""))  #122 (line in Coconut source)

        if not _coconut_match_check_3:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #124 (line in Coconut source)
                state = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                state = _coconut_match_set_name_state  #124 (line in Coconut source)

                return _coconut_tail_call_of(resetState)(state)  #124 (line in Coconut source)



        if _coconut_match_check_3 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reset_used:', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




@_coconut_tco  #127 (line in Coconut source)
def shakeLiveFilesDatabase(db: ShakeDatabase) -> IO[T.List[str]]:  #127 (line in Coconut source)
    """
    shakeLiveFilesDatabase :: ShakeDatabase -> IO [FilePath]
    -- every file that the last run needed
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_with_open)(db.use, "shakeLiveFilesDatabase", ident, lambda _: IO(lambda: liveFiles(db.state)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeLiveFilesDatabase)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def shakeProfileDatabase(db: ShakeDatabase, path: str) -> IO[Unit]:  #135 (line in Coconut source)
    """
    shakeProfileDatabase :: ShakeDatabase -> FilePath -> IO ()
    -- writes a report (see shakeReport)
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(_with_open)(db.use, "shakeProfileDatabase", ident, lambda _: profileState(db.state, path))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeProfileDatabase)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def shakeErrorsDatabase(db: ShakeDatabase) -> IO[T.List[(_coconut.typing.Tuple[str, BaseException])]]:  #143 (line in Coconut source)
    """
    shakeErrorsDatabase :: ShakeDatabase -> IO [(String, SomeException)]
    -- everything that failed in the last run, and why
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_with_open)(db.use, "shakeErrorsDatabase", ident, lambda _: IO(lambda: errorsOf(db.state)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeErrorsDatabase)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def shake(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[Unit]:  #151 (line in Coconut source)
    """
    shake :: ShakeOptions -> Rules () -> IO ()
    -- runs a build: shake(shakeOptions, rules)
    """  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #156 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        _coconut_match_check_4 = False  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_sentinel  #156 (line in Coconut source)
            after = _coconut_sentinel  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if _coconut_match_args_len == 1:  #156 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #156 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #156 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_13[1]  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_4 = True  #156 (line in Coconut source)
        if _coconut_match_check_4:  #156 (line in Coconut source)
            after = _coconut_match_set_name_after  #156 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #156 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, after)) => shakeRunAfter(opts, after)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
        if _coconut_match_check_4 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, after)) => shakeRunAfter(opts, after)', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
        return _coconut_tail_call_of(shakeRunAfter)(opts, after)  #157 (line in Coconut source)

    return _coconut_tail_call_of((bind))(shakeWithDatabase(opts, rules, lambda db: (seqM)(shakeOneShotDatabase(db), shakeRunDatabase(db, []))), (_coconut_lambda_1))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shake)  #151 (line in Coconut source)


__all__ = [  #161 (line in Coconut source)
    "ShakeDatabase",  #162 (line in Coconut source)
    "shakeOpenDatabase",  #163 (line in Coconut source)
    "shakeWithDatabase",  #164 (line in Coconut source)
    "shakeOneShotDatabase",  #165 (line in Coconut source)
    "shakeRunDatabase",  #166 (line in Coconut source)
    "shakeLiveFilesDatabase",  #167 (line in Coconut source)
    "shakeProfileDatabase",  #168 (line in Coconut source)
    "shakeErrorsDatabase",  #169 (line in Coconut source)
    "shake"]  #170 (line in Coconut source)
