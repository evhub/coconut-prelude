#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc67a7017

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/Acquire.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acquire (from the resourcet package): resources, along with how to free
them, as values that can be combined.

    @do
    async def connection() -> Acquire[T.Any]:
        config = await mkAcquire(openFile("config", ReadMode), hClose)
        address = await liftIO(hGetLine(config))
        return mkAcquire(connect(address), disconnect)

    with_(connection(), conn => ...)
    # disconnects and closes the config file when it's done, or if it fails

An Acquire can also be used in a ResourceT, with allocateAcquire.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import asActionOf  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import seqM  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.Control.Exception import _calling  #22 (line in Coconut source)
from prelude.Control.Exception import catch  #22 (line in Coconut source)
from prelude.Control.Exception import finally_  #22 (line in Coconut source)
from prelude.Control.Exception import mask  #22 (line in Coconut source)
from prelude.Control.Exception import throwIO  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #23 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    _Free = _coconut.TypeAliasType("_Free", '_coconut.typing.Callable[[ReleaseType], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _Free = _coconut_type_alias('_Free', '_coconut.typing.Callable[[ReleaseType], IO[Unit]]', _coconut.globals())  #25 (line in Coconut source)



class _coconut_union_ReleaseType(_coconut.union_base):  #28 (line in Coconut source)
    """
    data ReleaseType = ReleaseEarly | ReleaseNormal | ReleaseExceptionWith SomeException
    -- why a resource is being freed: something released it, what used it
    --  finished, or what used it failed
    """  #33 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReleaseEarly], _coconut.typing.Type[ReleaseNormal], _coconut.typing.Type[ReleaseExceptionWith]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReleaseType]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('ReleaseEarly', 'ReleaseNormal', 'ReleaseExceptionWith')  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ReleaseType = _coconut.class_named(_coconut_py_str('ReleaseType'))(_coconut_union_ReleaseType)  #28 (line in Coconut source)
class ReleaseEarly(_coconut_union_ReleaseType, _coconut.collections.namedtuple("ReleaseEarly", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class ReleaseNormal(_coconut_union_ReleaseType, _coconut.collections.namedtuple("ReleaseNormal", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class ReleaseExceptionWith(_coconut_union_ReleaseType, _coconut.NamedTuple("ReleaseExceptionWith", [("exc", 'BaseException')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('exc',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        exc: BaseException  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #36 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    ReleaseType: _coconut.typing.TypeAlias = ReleaseEarly | ReleaseNormal | ReleaseExceptionWith  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_ReleaseType.__union_variants__ = (ReleaseEarly, ReleaseNormal, ReleaseExceptionWith)  #28 (line in Coconut source)
    _coconut_union_ReleaseType.__union__ = _coconut_union_ReleaseType  #28 (line in Coconut source)
    ReleaseType = _coconut_union_ReleaseType  #28 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Acquire(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, _Free])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('run',)  #39 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, _Free])]]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, _Free])]]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Acquire(_coconut.NamedTuple("Acquire", [("run", '_coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, _Free])]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Acquire(_coconut_data_fields_Acquire[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    newtype Acquire a
    -- how to get a resource, and how to free it: a Monad, whose binds free
    --  their resources in the opposite order
    """  #44 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('run',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, _Free])]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)

    @staticmethod  #45 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Acquire[_coconut_typevar_B_0]:  #46 (line in Coconut source)
        return Acquire(lambda _: pure((x, _nothing_to_free)))  #46 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Acquire[_coconut_typevar_B_1]:  #48 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                restore = _coconut.typing.cast(_coconut.typing.Any, None)  #50 (line in Coconut source)
            else:  #49 (line in Coconut source)
                try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #49 (line in Coconut source)
                except _coconut.NameError: pass  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), free)) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #50 (line in Coconut source)
            else:  #49 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #49 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
                    if TYPE_CHECKING:  #49 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #49 (line in Coconut source)
                        _coconut_match_set_name_free = _coconut.unmatched  #49 (line in Coconut source)
                        x = _coconut.unmatched  #50 (line in Coconut source)
                        free = _coconut.unmatched  #50 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #49 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #49 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #49 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #49 (line in Coconut source)
                    _coconut_match_set_name_free = _coconut_match_temp_0[1]  #49 (line in Coconut source)
                    if _coconut_match_kwargs:  #49 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                    x = _coconut_match_set_name_x  #49 (line in Coconut source)
                    free = _coconut_match_set_name_free  #49 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #49 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, free))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
                    return (func(x), free)  #50 (line in Coconut source)

            return _coconut_lambda_0  #49 (line in Coconut source)
        return Acquire(  #49 (line in Coconut source)
            lambda restore: self.run(restore).__fmap__(((lambda _coconut_lambda_arg_0: ([((func(x), free)) for [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, ))))))  #50 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Acquire[_coconut_typevar_B_2]]) -> Acquire[_coconut_typevar_B_2]:  #53 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                restore = _coconut.typing.cast(_coconut.typing.Any, None)  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                try: restore = _coconut_lambda_locals_1['restore'] if 'restore' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #54 (line in Coconut source)
                except _coconut.NameError: pass  #54 (line in Coconut source)
            @_coconut_tco  #54 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #54 (line in Coconut source)
                    _coconut_match_set_name_free = _coconut.unmatched  #54 (line in Coconut source)
                    x = _coconut.unmatched  #54 (line in Coconut source)
                    free = _coconut.unmatched  #54 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #54 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #54 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #54 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #54 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #54 (line in Coconut source)
                _coconut_match_set_name_free = _coconut_match_temp_1[1]  #54 (line in Coconut source)
                if _coconut_match_kwargs:  #54 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                free = _coconut_match_set_name_free  #54 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #54 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, free))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
                def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #54 (line in Coconut source)
                    if TYPE_CHECKING:  #54 (line in Coconut source)
                        restore = _coconut.typing.cast(_coconut.typing.Any, None)  #54 (line in Coconut source)
                    else:  #54 (line in Coconut source)
                        try: restore = _coconut_lambda_locals_2['restore'] if 'restore' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #54 (line in Coconut source)
                        except _coconut.NameError: pass  #54 (line in Coconut source)
                    if TYPE_CHECKING:  #54 (line in Coconut source)
                        _coconut_lambda_2 = (  #56 (line in Coconut source)
                            lambda _coconut_lambda_arg_0: ([((  #55 (line in Coconut source)
                                (y, lambda how: finally_(free_y(how), free(how))))) for  #56 (line in Coconut source)
                            [y, free_y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #55 (line in Coconut source)
                    else:  #54 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
                        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
                            if TYPE_CHECKING:  #54 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut.unmatched  #54 (line in Coconut source)
                                _coconut_match_set_name_free_y = _coconut.unmatched  #54 (line in Coconut source)
                                y = _coconut.unmatched  #54 (line in Coconut source)
                                free_y = _coconut.unmatched  #54 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)
                            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #54 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #54 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((y, free_y))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #54 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((y, free_y))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_2[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_free_y = _coconut_match_temp_2[1]  #54 (line in Coconut source)
                            if _coconut_match_kwargs:  #54 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((y, free_y))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                            y = _coconut_match_set_name_y  #54 (line in Coconut source)
                            free_y = _coconut_match_set_name_free_y  #54 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #54 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, free_y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
                            return ((y, lambda how: finally_(free_y(how), free(how))))  #56 (line in Coconut source)

                    return _coconut_lambda_2  #54 (line in Coconut source)
                return _coconut_tail_call_of(_freeing(free, asAcquire(func(x)).run(restore)).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #55 (line in Coconut source)
                        (y, lambda how: finally_(free_y(how), free(how))))) for  #56 (line in Coconut source)
                    [y, free_y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or  #55 (line in Coconut source)
                    (lambda: (lambda: restore, )))))  #54 (line in Coconut source)

            return _coconut_lambda_1  #54 (line in Coconut source)
        return Acquire(lambda restore: self.run(restore).__bind__(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #54 (line in Coconut source)
            (lambda: (lambda: restore, )))))  #55 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __liftIO__(io: IO[_coconut_typevar_B_3]) -> Acquire[_coconut_typevar_B_3]:  #61 (line in Coconut source)
        return Acquire(lambda restore: restore(io).__fmap__(lambda x: (x, _nothing_to_free)))  #62 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return "<Acquire>"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def asAcquire(a: T.Any) -> Acquire[T.Any]:  #67 (line in Coconut source)
    """
    asAcquire :: Acquire a -> Acquire a
    -- resolves placeholders like pure(x) to Acquire
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(a, _nullAcquire)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asAcquire)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _nothing_to_free(_: ReleaseType) -> IO[Unit]:  #75 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_to_free)  #75 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def _freeing(free: _Free, action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #78 (line in Coconut source)
    """action, but frees the resource if it fails."""  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _coconut_lambda_3(e: BaseException):  #81 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(free(ReleaseExceptionWith(e)), throwIO(e))  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #80 (line in Coconut source)
        lambda: {"BaseException": lambda: BaseException})  #81 (line in Coconut source)



    return _coconut_tail_call_of(catch)(  #80 (line in Coconut source)
        action, _coconut_lambda_3)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_freeing)  #78 (line in Coconut source)


_nullAcquire: Acquire[None] = Acquire.__pure__(None)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def mkAcquire(create: IO[_coconut_typevar_A_2], free: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[Unit]]) -> Acquire[_coconut_typevar_A_2]:  #88 (line in Coconut source)
    """
    mkAcquire :: IO a -> (a -> IO ()) -> Acquire a
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(mkAcquireType)(create, lambda x, _: free(x))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAcquire)  #88 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #95 (line in Coconut source)

def mkAcquireType(create: IO[_coconut_typevar_A_3], free: _coconut.typing.Callable[[_coconut_typevar_A_3, ReleaseType], IO[Unit]]) -> Acquire[_coconut_typevar_A_3]:  #95 (line in Coconut source)
    """
    mkAcquireType :: IO a -> (a -> ReleaseType -> IO ()) -> Acquire a
    -- free also gets the reason why it was called
    """  #99 (line in Coconut source)
    return Acquire(lambda _: create.__fmap__(lambda x: (x, _coconut_partial(free, x))))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAcquireType)  #95 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def with_(resource: Acquire[_coconut_typevar_A_4], use: _coconut.typing.Callable[[_coconut_typevar_A_4], T.Any]) -> T.Any:  #103 (line in Coconut source)
    """
    with :: MonadUnliftIO m => Acquire a -> (a -> m b) -> m b
    -- runs use with the resource, which is freed when it's done or fails; it
    --  can be in any stack of transformers over IO
    """  #108 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            restore = run = _coconut.typing.cast(_coconut.typing.Any, None)  #109 (line in Coconut source)
        else:  #109 (line in Coconut source)
            try: restore = _coconut_lambda_locals_3['restore'] if 'restore' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #109 (line in Coconut source)
            except _coconut.NameError: pass  #109 (line in Coconut source)
            try: run = _coconut_lambda_locals_3['run'] if 'run' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #109 (line in Coconut source)
            except _coconut.NameError: pass  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_lambda_4 = (  #111 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #110 (line in Coconut source)
                    _freeing(free, restore(_calling(_coconut_base_compose(use, (run, 0, False)), x))).__bind__(  #111 (line in Coconut source)
                        lambda result: (seqM)(free(ReleaseNormal()), pure(result))))) for  #112 (line in Coconut source)
                [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #110 (line in Coconut source)
        else:  #109 (line in Coconut source)
            @_coconut_tco  #109 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
            def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #109 (line in Coconut source)
                    _coconut_match_set_name_free = _coconut.unmatched  #109 (line in Coconut source)
                    x = _coconut.unmatched  #109 (line in Coconut source)
                    free = _coconut.unmatched  #109 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #109 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #109 (line in Coconut source)
                _coconut_match_set_name_free = _coconut_match_temp_3[1]  #109 (line in Coconut source)
                if _coconut_match_kwargs:  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, free))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                free = _coconut_match_set_name_free  #109 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, free))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                return _coconut_tail_call_of(_freeing(free, restore(_calling(_coconut_base_compose(use, (run, 0, False)), x))).__bind__)(  #111 (line in Coconut source)
                            lambda result: (seqM)(free(ReleaseNormal()), pure(result)))  #112 (line in Coconut source)

        return _coconut_lambda_4  #109 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: mask(lambda restore: (  #109 (line in Coconut source)
        asAcquire(resource).run(restore).__bind__(((lambda _coconut_lambda_arg_0: ([((  #110 (line in Coconut source)
            _freeing(free, restore(_calling(_coconut_base_compose(use, (run, 0, False)), x))).__bind__(  #111 (line in Coconut source)
                lambda result: (seqM)(free(ReleaseNormal()), pure(result))))) for  #112 (line in Coconut source)
        [x, free] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: run, ))))))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #103 (line in Coconut source)


withAcquire = with_  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def allocateAcquire(resource: Acquire[T.Any]) -> T.Any:  #121 (line in Coconut source)
    """
    allocateAcquire :: MonadResource m => Acquire a -> m (ReleaseKey, a)
    -- gets a resource that the ResourceT frees at the end, if it isn't
    --  released before that
    """  #126 (line in Coconut source)
    from prelude.Control.Monad.Trans.Resource import _allocate_type  #127 (line in Coconut source)
    return _coconut_tail_call_of(_allocate_type)(asAcquire(resource))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocateAcquire)  #121 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "ReleaseEarly",  #132 (line in Coconut source)
    "ReleaseNormal",  #133 (line in Coconut source)
    "ReleaseExceptionWith",  #134 (line in Coconut source)
    "ReleaseType",  #135 (line in Coconut source)
    "Acquire",  #136 (line in Coconut source)
    "asAcquire",  #137 (line in Coconut source)
    "mkAcquire",  #138 (line in Coconut source)
    "mkAcquireType",  #139 (line in Coconut source)
    "with_",  #140 (line in Coconut source)
    "withAcquire",  #141 (line in Coconut source)
    "allocateAcquire"]  #142 (line in Coconut source)
