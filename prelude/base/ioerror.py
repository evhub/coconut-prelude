#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca722395

# Compiled with Coconut version 3.3.1-post_dev13
# This file was compiled from ../../prelude-source/base/ioerror.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
IOErrors (Python's OSErrors) as Haskell sees them: their IOErrorType,
location, description, handle, and file name, which System.IO.Error
exports.

An IOError is any OSError (or EOFError, which Python raises at the end of
input). Its IOErrorType comes from its class and errno (FileNotFoundError
is "does not exist", PermissionError is "permission denied", ...), its
description is its strerror, and its file name is its filename; the
location and handle, which Python's exceptions don't have, are kept in
ioe_location and ioe_handle attributes. The IOErrors the prelude makes
(mkIOError, userError, and those the ioeSet functions return) are ordinary
OSErrors of the matching class, so Python code can catch them as usual.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev13', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)
import errno as _errno  #17 (line in Coconut source)

from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)


class _UserIOError(OSError):  #22 (line in Coconut source)
    """The IOError userError makes (an OSError, so Python code can catch it too)."""  #23 (line in Coconut source)


class _EOFIOError(OSError, EOFError):  #26 (line in Coconut source)
    """The IOError for reading past the end of input (both an OSError and an EOFError)."""  #27 (line in Coconut source)


class _coconut_union_IOErrorType(_coconut.union_base):  #30 (line in Coconut source)
    """
    data IOErrorType = AlreadyExists | NoSuchThing | ResourceBusy | ...
    -- shown as in GHC ("does not exist", "permission denied", ...)
    """  #34 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlreadyExists], _coconut.typing.Type[NoSuchThing], _coconut.typing.Type[ResourceBusy], _coconut.typing.Type[ResourceExhausted], _coconut.typing.Type[EOF], _coconut.typing.Type[IllegalOperation], _coconut.typing.Type[PermissionDenied], _coconut.typing.Type[UserError], _coconut.typing.Type[UnsatisfiedConstraints], _coconut.typing.Type[SystemFailure], _coconut.typing.Type[ProtocolError], _coconut.typing.Type[OtherError], _coconut.typing.Type[InvalidArgument], _coconut.typing.Type[InappropriateType], _coconut.typing.Type[HardwareFault], _coconut.typing.Type[UnsupportedOperation], _coconut.typing.Type[TimeExpired], _coconut.typing.Type[ResourceVanished], _coconut.typing.Type[Interrupted]], ...]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('AlreadyExists', 'NoSuchThing', 'ResourceBusy', 'ResourceExhausted', 'EOF', 'IllegalOperation', 'PermissionDenied', 'UserError', 'UnsatisfiedConstraints', 'SystemFailure', 'ProtocolError', 'OtherError', 'InvalidArgument', 'InappropriateType', 'HardwareFault', 'UnsupportedOperation', 'TimeExpired', 'ResourceVanished', 'Interrupted')  #30 (line in Coconut source)

    def __show__(self: IOErrorType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _type_names[type(self).__name__]  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __str__(self: IOErrorType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #58 (line in Coconut source)



_coconut_union_IOErrorType.__name__ = _coconut_union_IOErrorType.__qualname__ = _coconut_py_str('IOErrorType')  #30 (line in Coconut source)
class AlreadyExists(_coconut_union_IOErrorType, _coconut.collections.namedtuple("AlreadyExists", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class NoSuchThing(_coconut_union_IOErrorType, _coconut.collections.namedtuple("NoSuchThing", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class ResourceBusy(_coconut_union_IOErrorType, _coconut.collections.namedtuple("ResourceBusy", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class ResourceExhausted(_coconut_union_IOErrorType, _coconut.collections.namedtuple("ResourceExhausted", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class EOF(_coconut_union_IOErrorType, _coconut.collections.namedtuple("EOF", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class IllegalOperation(_coconut_union_IOErrorType, _coconut.collections.namedtuple("IllegalOperation", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class PermissionDenied(_coconut_union_IOErrorType, _coconut.collections.namedtuple("PermissionDenied", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class UserError(_coconut_union_IOErrorType, _coconut.collections.namedtuple("UserError", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class UnsatisfiedConstraints(_coconut_union_IOErrorType, _coconut.collections.namedtuple("UnsatisfiedConstraints", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class SystemFailure(_coconut_union_IOErrorType, _coconut.collections.namedtuple("SystemFailure", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class ProtocolError(_coconut_union_IOErrorType, _coconut.collections.namedtuple("ProtocolError", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class OtherError(_coconut_union_IOErrorType, _coconut.collections.namedtuple("OtherError", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class InvalidArgument(_coconut_union_IOErrorType, _coconut.collections.namedtuple("InvalidArgument", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class InappropriateType(_coconut_union_IOErrorType, _coconut.collections.namedtuple("InappropriateType", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class HardwareFault(_coconut_union_IOErrorType, _coconut.collections.namedtuple("HardwareFault", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class UnsupportedOperation(_coconut_union_IOErrorType, _coconut.collections.namedtuple("UnsupportedOperation", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class TimeExpired(_coconut_union_IOErrorType, _coconut.collections.namedtuple("TimeExpired", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class ResourceVanished(_coconut_union_IOErrorType, _coconut.collections.namedtuple("ResourceVanished", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Interrupted(_coconut_union_IOErrorType, _coconut.collections.namedtuple("Interrupted", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    IOErrorType = AlreadyExists | NoSuchThing | ResourceBusy | ResourceExhausted | EOF | IllegalOperation | PermissionDenied | UserError | UnsatisfiedConstraints | SystemFailure | ProtocolError | OtherError | InvalidArgument | InappropriateType | HardwareFault | UnsupportedOperation | TimeExpired | ResourceVanished | Interrupted  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_IOErrorType.__union_variants__ = (AlreadyExists, NoSuchThing, ResourceBusy, ResourceExhausted, EOF, IllegalOperation, PermissionDenied, UserError, UnsatisfiedConstraints, SystemFailure, ProtocolError, OtherError, InvalidArgument, InappropriateType, HardwareFault, UnsupportedOperation, TimeExpired, ResourceVanished, Interrupted)  #30 (line in Coconut source)
    IOErrorType = _coconut_union_IOErrorType  #30 (line in Coconut source)

_type_names: T.Dict[str, str] = {"AlreadyExists": "already exists", "NoSuchThing": "does not exist", "ResourceBusy": "resource busy", "ResourceExhausted": "resource exhausted", "EOF": "end of file", "IllegalOperation": "illegal operation", "PermissionDenied": "permission denied", "UserError": "user error", "UnsatisfiedConstraints": "unsatisfied constraints", "SystemFailure": "system error", "ProtocolError": "protocol error", "OtherError": "failed", "InvalidArgument": "invalid argument", "InappropriateType": "inappropriate type", "HardwareFault": "hardware fault", "UnsupportedOperation": "unsupported operation", "TimeExpired": "timeout", "ResourceVanished": "resource vanished", "Interrupted": "interrupted"}  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: the errno each IOErrorType gets when the prelude makes an IOError of it,
#: so that the OSError is of the matching class (FileNotFoundError, ...)
_errnos: T.Dict[str, int] = {"AlreadyExists": _errno.EEXIST, "NoSuchThing": _errno.ENOENT, "ResourceBusy": _errno.EBUSY, "ResourceExhausted": _errno.ENOSPC, "PermissionDenied": _errno.EACCES, "InvalidArgument": _errno.EINVAL, "UnsupportedOperation": _errno.EOPNOTSUPP, "TimeExpired": _errno.ETIMEDOUT, "ResourceVanished": _errno.EPIPE, "Interrupted": _errno.EINTR, "HardwareFault": _errno.EIO}  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

#: the IOErrorType of an OSError whose class doesn't decide it, by errno
_errno_types: T.Dict[int, IOErrorType] = {_errno.EBUSY: ResourceBusy(), _errno.ENOSPC: ResourceExhausted(), _errno.EDQUOT: ResourceExhausted(), _errno.EMFILE: ResourceExhausted(), _errno.ENOMEM: ResourceExhausted(), _errno.EINVAL: InvalidArgument(), _errno.EOPNOTSUPP: UnsupportedOperation(), _errno.EIO: HardwareFault(), _errno.EBADF: InvalidArgument(), _errno.EROFS: PermissionDenied(), _errno.EPROTO: ProtocolError()}  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def ioeGetErrorType(e: BaseException) -> IOErrorType:  #115 (line in Coconut source)
        """
    ioeGetErrorType :: IOError -> IOErrorType
    """  #115 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_mark_as_match  #118 (line in Coconut source)
    def ioeGetErrorType(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """
    ioeGetErrorType :: IOError -> IOErrorType
    """  #115 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #115 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #115 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #115 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #120 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                e = _coconut_sentinel  #120 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #120 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_0  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                if _coconut_match_set_name_e is not _coconut_sentinel:  #120 (line in Coconut source)
                    e = _coconut_match_set_name_e  #120 (line in Coconut source)
            if _coconut_match_check_0 and not ("ioe_type" in vars(e)):  #120 (line in Coconut source)
                _coconut_match_check_0 = False  #120 (line in Coconut source)

            if _coconut_match_check_0:  #120 (line in Coconut source)

                    if TYPE_CHECKING:  #120 (line in Coconut source)
                        assert "ioe_type" in vars(e)  #120 (line in Coconut source)
                    return vars(e)["ioe_type"]  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], _UserIOError)):  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #121 (line in Coconut source)
                    _coconut_match_temp_2 = _UserIOError  #121 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, _coconut_match_temp_2)):  #121 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(_coconut_match_temp_2, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_2)  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
                if _coconut_match_check_0:  #121 (line in Coconut source)
                    _coconut_match_check_0 = False  #121 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #121 (line in Coconut source)
                        if _coconut_match_temp_3:  #121 (line in Coconut source)
                            _coconut_match_temp_4 = (_coconut_tuple_len(_coconut_match_temp_1) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_1) <= _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_1, i) == _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_1, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_1) == 0  #121 (line in Coconut source)
                            if _coconut_match_temp_4:  #121 (line in Coconut source)
                                _coconut_match_check_0 = True  #121 (line in Coconut source)

                    if not _coconut_match_check_0:  #121 (line in Coconut source)
                        if not _coconut_match_temp_3:  #121 (line in Coconut source)
                            if TYPE_CHECKING:  #121 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_1, _UserIOError)  #121 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_self_match(_UserIOError, _coconut_match_temp_1)  # type: _coconut.bool  #121 (line in Coconut source)
                            else:  #121 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_self_match(_UserIOError, _coconut_match_temp_1)  # type: _coconut.bool  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
                        if _coconut_match_check_0:  #121 (line in Coconut source)
                            _coconut_match_check_0 = False  #121 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #121 (line in Coconut source)
                                if _coconut_match_temp_5:  #121 (line in Coconut source)
                                    _coconut_match_check_0 = True  #121 (line in Coconut source)

                            if not _coconut_match_check_0:  #121 (line in Coconut source)
                                if not _coconut_match_temp_5:  #121 (line in Coconut source)
                                    _coconut_match_temp_6 = _coconut.getattr(_UserIOError, '__match_args__', ())  # type: _coconut.typing.Any  #121 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple):  #121 (line in Coconut source)
                                        raise _coconut.TypeError("_UserIOError.__match_args__ must be a tuple")  #121 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_6) < 0:  #121 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_UserIOError' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #121 (line in Coconut source)
                                    _coconut_match_check_0 = True  #121 (line in Coconut source)





            if _coconut_match_check_0:  #121 (line in Coconut source)

                    return _coconut_tail_call_of(UserError)()  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if not TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #122 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], EOFError)):  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #122 (line in Coconut source)
                    _coconut_match_temp_8 = EOFError  #122 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, _coconut_match_temp_8)):  #122 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
                if _coconut_match_check_0:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #122 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #122 (line in Coconut source)
                        if _coconut_match_temp_9:  #122 (line in Coconut source)
                            _coconut_match_temp_10 = (_coconut_tuple_len(_coconut_match_temp_7) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_7) <= _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_7, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_7, i) == _coconut.getattr(_coconut_match_temp_7, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_7, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_7) == 0  #122 (line in Coconut source)
                            if _coconut_match_temp_10:  #122 (line in Coconut source)
                                _coconut_match_check_0 = True  #122 (line in Coconut source)

                    if not _coconut_match_check_0:  #122 (line in Coconut source)
                        if not _coconut_match_temp_9:  #122 (line in Coconut source)
                            if TYPE_CHECKING:  #122 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_7, EOFError)  #122 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_self_match(EOFError, _coconut_match_temp_7)  # type: _coconut.bool  #122 (line in Coconut source)
                            else:  #122 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_self_match(EOFError, _coconut_match_temp_7)  # type: _coconut.bool  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
                        if _coconut_match_check_0:  #122 (line in Coconut source)
                            _coconut_match_check_0 = False  #122 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #122 (line in Coconut source)
                                if _coconut_match_temp_11:  #122 (line in Coconut source)
                                    _coconut_match_check_0 = True  #122 (line in Coconut source)

                            if not _coconut_match_check_0:  #122 (line in Coconut source)
                                if not _coconut_match_temp_11:  #122 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut.getattr(EOFError, '__match_args__', ())  # type: _coconut.typing.Any  #122 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #122 (line in Coconut source)
                                        raise _coconut.TypeError("EOFError.__match_args__ must be a tuple")  #122 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_12) < 0:  #122 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'EOFError' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #122 (line in Coconut source)
                                    _coconut_match_check_0 = True  #122 (line in Coconut source)





            if _coconut_match_check_0:  #122 (line in Coconut source)

                    return _coconut_tail_call_of(EOF)()  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], FileExistsError)):  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #123 (line in Coconut source)
                    _coconut_match_temp_14 = FileExistsError  #123 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, _coconut_match_temp_14)):  #123 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #123 (line in Coconut source)
                        if _coconut_match_temp_15:  #123 (line in Coconut source)
                            _coconut_match_temp_16 = (_coconut_tuple_len(_coconut_match_temp_13) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_13) <= _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_13, i) == _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_13, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_13) == 0  #123 (line in Coconut source)
                            if _coconut_match_temp_16:  #123 (line in Coconut source)
                                _coconut_match_check_0 = True  #123 (line in Coconut source)

                    if not _coconut_match_check_0:  #123 (line in Coconut source)
                        if not _coconut_match_temp_15:  #123 (line in Coconut source)
                            if TYPE_CHECKING:  #123 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_13, FileExistsError)  #123 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_self_match(FileExistsError, _coconut_match_temp_13)  # type: _coconut.bool  #123 (line in Coconut source)
                            else:  #123 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_self_match(FileExistsError, _coconut_match_temp_13)  # type: _coconut.bool  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
                        if _coconut_match_check_0:  #123 (line in Coconut source)
                            _coconut_match_check_0 = False  #123 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #123 (line in Coconut source)
                                if _coconut_match_temp_17:  #123 (line in Coconut source)
                                    _coconut_match_check_0 = True  #123 (line in Coconut source)

                            if not _coconut_match_check_0:  #123 (line in Coconut source)
                                if not _coconut_match_temp_17:  #123 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut.getattr(FileExistsError, '__match_args__', ())  # type: _coconut.typing.Any  #123 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_18, _coconut.tuple):  #123 (line in Coconut source)
                                        raise _coconut.TypeError("FileExistsError.__match_args__ must be a tuple")  #123 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_18) < 0:  #123 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'FileExistsError' only supports %s)" % (_coconut.len(_coconut_match_temp_18),))  #123 (line in Coconut source)
                                    _coconut_match_check_0 = True  #123 (line in Coconut source)





            if _coconut_match_check_0:  #123 (line in Coconut source)

                    return _coconut_tail_call_of(AlreadyExists)()  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], FileNotFoundError)):  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #124 (line in Coconut source)
                    _coconut_match_temp_20 = FileNotFoundError  #124 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, _coconut_match_temp_20)):  #124 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_match_check_0:  #124 (line in Coconut source)
                    _coconut_match_check_0 = False  #124 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
                        if _coconut_match_temp_21:  #124 (line in Coconut source)
                            _coconut_match_temp_22 = (_coconut_tuple_len(_coconut_match_temp_19) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_19) <= _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_19, i) == _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_19, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_19) == 0  #124 (line in Coconut source)
                            if _coconut_match_temp_22:  #124 (line in Coconut source)
                                _coconut_match_check_0 = True  #124 (line in Coconut source)

                    if not _coconut_match_check_0:  #124 (line in Coconut source)
                        if not _coconut_match_temp_21:  #124 (line in Coconut source)
                            if TYPE_CHECKING:  #124 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_19, FileNotFoundError)  #124 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_self_match(FileNotFoundError, _coconut_match_temp_19)  # type: _coconut.bool  #124 (line in Coconut source)
                            else:  #124 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_self_match(FileNotFoundError, _coconut_match_temp_19)  # type: _coconut.bool  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                        if _coconut_match_check_0:  #124 (line in Coconut source)
                            _coconut_match_check_0 = False  #124 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
                                if _coconut_match_temp_23:  #124 (line in Coconut source)
                                    _coconut_match_check_0 = True  #124 (line in Coconut source)

                            if not _coconut_match_check_0:  #124 (line in Coconut source)
                                if not _coconut_match_temp_23:  #124 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut.getattr(FileNotFoundError, '__match_args__', ())  # type: _coconut.typing.Any  #124 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_24, _coconut.tuple):  #124 (line in Coconut source)
                                        raise _coconut.TypeError("FileNotFoundError.__match_args__ must be a tuple")  #124 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_24) < 0:  #124 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'FileNotFoundError' only supports %s)" % (_coconut.len(_coconut_match_temp_24),))  #124 (line in Coconut source)
                                    _coconut_match_check_0 = True  #124 (line in Coconut source)





            if _coconut_match_check_0:  #124 (line in Coconut source)

                    return _coconut_tail_call_of(NoSuchThing)()  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], PermissionError)):  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
                if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #125 (line in Coconut source)
                    _coconut_match_temp_26 = PermissionError  #125 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, _coconut_match_temp_26)):  #125 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_26, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_26)  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                        if _coconut_match_temp_27:  #125 (line in Coconut source)
                            _coconut_match_temp_28 = (_coconut_tuple_len(_coconut_match_temp_25) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_25) <= _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_25, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_25, i) == _coconut.getattr(_coconut_match_temp_25, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_25, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_25) == 0  #125 (line in Coconut source)
                            if _coconut_match_temp_28:  #125 (line in Coconut source)
                                _coconut_match_check_0 = True  #125 (line in Coconut source)

                    if not _coconut_match_check_0:  #125 (line in Coconut source)
                        if not _coconut_match_temp_27:  #125 (line in Coconut source)
                            if TYPE_CHECKING:  #125 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_25, PermissionError)  #125 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_self_match(PermissionError, _coconut_match_temp_25)  # type: _coconut.bool  #125 (line in Coconut source)
                            else:  #125 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_self_match(PermissionError, _coconut_match_temp_25)  # type: _coconut.bool  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                        if _coconut_match_check_0:  #125 (line in Coconut source)
                            _coconut_match_check_0 = False  #125 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                                if _coconut_match_temp_29:  #125 (line in Coconut source)
                                    _coconut_match_check_0 = True  #125 (line in Coconut source)

                            if not _coconut_match_check_0:  #125 (line in Coconut source)
                                if not _coconut_match_temp_29:  #125 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut.getattr(PermissionError, '__match_args__', ())  # type: _coconut.typing.Any  #125 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple):  #125 (line in Coconut source)
                                        raise _coconut.TypeError("PermissionError.__match_args__ must be a tuple")  #125 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_30) < 0:  #125 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'PermissionError' only supports %s)" % (_coconut.len(_coconut_match_temp_30),))  #125 (line in Coconut source)
                                    _coconut_match_check_0 = True  #125 (line in Coconut source)





            if _coconut_match_check_0:  #125 (line in Coconut source)

                    return _coconut_tail_call_of(PermissionDenied)()  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                _coconut_match_check_0 = False  #126 (line in Coconut source)
                if not _coconut_match_check_0:  #126 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_temp_32 = BrokenPipeError  #126 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, _coconut_match_temp_32)):  #126 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.getattr(_coconut_match_temp_32, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_32)  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
                    if _coconut_match_check_0:  #126 (line in Coconut source)
                        _coconut_match_check_0 = False  #126 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                            if _coconut_match_temp_33:  #126 (line in Coconut source)
                                _coconut_match_temp_34 = (_coconut_tuple_len(_coconut_match_temp_31) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_31) <= _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_31, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_31, i) == _coconut.getattr(_coconut_match_temp_31, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_31, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_31) == 0  #126 (line in Coconut source)
                                if _coconut_match_temp_34:  #126 (line in Coconut source)
                                    _coconut_match_check_0 = True  #126 (line in Coconut source)

                        if not _coconut_match_check_0:  #126 (line in Coconut source)
                            if not _coconut_match_temp_33:  #126 (line in Coconut source)
                                if TYPE_CHECKING:  #126 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_31, BrokenPipeError)  #126 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut_self_match(BrokenPipeError, _coconut_match_temp_31)  # type: _coconut.bool  #126 (line in Coconut source)
                                else:  #126 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut_self_match(BrokenPipeError, _coconut_match_temp_31)  # type: _coconut.bool  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                            if _coconut_match_check_0:  #126 (line in Coconut source)
                                _coconut_match_check_0 = False  #126 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                                    if _coconut_match_temp_35:  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)

                                if not _coconut_match_check_0:  #126 (line in Coconut source)
                                    if not _coconut_match_temp_35:  #126 (line in Coconut source)
                                        _coconut_match_temp_36 = _coconut.getattr(BrokenPipeError, '__match_args__', ())  # type: _coconut.typing.Any  #126 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_36, _coconut.tuple):  #126 (line in Coconut source)
                                            raise _coconut.TypeError("BrokenPipeError.__match_args__ must be a tuple")  #126 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_36) < 0:  #126 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'BrokenPipeError' only supports %s)" % (_coconut.len(_coconut_match_temp_36),))  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)





                if not _coconut_match_check_0:  #126 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_temp_38 = ConnectionResetError  #126 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_37, _coconut_match_temp_38)):  #126 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut.getattr(_coconut_match_temp_38, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_38)  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
                    if _coconut_match_check_0:  #126 (line in Coconut source)
                        _coconut_match_check_0 = False  #126 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                            if _coconut_match_temp_39:  #126 (line in Coconut source)
                                _coconut_match_temp_40 = (_coconut_tuple_len(_coconut_match_temp_37) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_37, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_37) <= _coconut.len(_coconut.getattr(_coconut_match_temp_37, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_37, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_37, i) == _coconut.getattr(_coconut_match_temp_37, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_37, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_37, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_37) == 0  #126 (line in Coconut source)
                                if _coconut_match_temp_40:  #126 (line in Coconut source)
                                    _coconut_match_check_0 = True  #126 (line in Coconut source)

                        if not _coconut_match_check_0:  #126 (line in Coconut source)
                            if not _coconut_match_temp_39:  #126 (line in Coconut source)
                                if TYPE_CHECKING:  #126 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_37, ConnectionResetError)  #126 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut_self_match(ConnectionResetError, _coconut_match_temp_37)  # type: _coconut.bool  #126 (line in Coconut source)
                                else:  #126 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut_self_match(ConnectionResetError, _coconut_match_temp_37)  # type: _coconut.bool  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                            if _coconut_match_check_0:  #126 (line in Coconut source)
                                _coconut_match_check_0 = False  #126 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                                    if _coconut_match_temp_41:  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)

                                if not _coconut_match_check_0:  #126 (line in Coconut source)
                                    if not _coconut_match_temp_41:  #126 (line in Coconut source)
                                        _coconut_match_temp_42 = _coconut.getattr(ConnectionResetError, '__match_args__', ())  # type: _coconut.typing.Any  #126 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_42, _coconut.tuple):  #126 (line in Coconut source)
                                            raise _coconut.TypeError("ConnectionResetError.__match_args__ must be a tuple")  #126 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_42) < 0:  #126 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'ConnectionResetError' only supports %s)" % (_coconut.len(_coconut_match_temp_42),))  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)





                if not _coconut_match_check_0:  #126 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_temp_44 = ConnectionAbortedError  #126 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, _coconut_match_temp_44)):  #126 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
                    if _coconut_match_check_0:  #126 (line in Coconut source)
                        _coconut_match_check_0 = False  #126 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                            if _coconut_match_temp_45:  #126 (line in Coconut source)
                                _coconut_match_temp_46 = (_coconut_tuple_len(_coconut_match_temp_43) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_43) <= _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_43, i) == _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_43, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_43) == 0  #126 (line in Coconut source)
                                if _coconut_match_temp_46:  #126 (line in Coconut source)
                                    _coconut_match_check_0 = True  #126 (line in Coconut source)

                        if not _coconut_match_check_0:  #126 (line in Coconut source)
                            if not _coconut_match_temp_45:  #126 (line in Coconut source)
                                if TYPE_CHECKING:  #126 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_43, ConnectionAbortedError)  #126 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut_self_match(ConnectionAbortedError, _coconut_match_temp_43)  # type: _coconut.bool  #126 (line in Coconut source)
                                else:  #126 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut_self_match(ConnectionAbortedError, _coconut_match_temp_43)  # type: _coconut.bool  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                            if _coconut_match_check_0:  #126 (line in Coconut source)
                                _coconut_match_check_0 = False  #126 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                                    if _coconut_match_temp_47:  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)

                                if not _coconut_match_check_0:  #126 (line in Coconut source)
                                    if not _coconut_match_temp_47:  #126 (line in Coconut source)
                                        _coconut_match_temp_48 = _coconut.getattr(ConnectionAbortedError, '__match_args__', ())  # type: _coconut.typing.Any  #126 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple):  #126 (line in Coconut source)
                                            raise _coconut.TypeError("ConnectionAbortedError.__match_args__ must be a tuple")  #126 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_48) < 0:  #126 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'ConnectionAbortedError' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #126 (line in Coconut source)
                                        _coconut_match_check_0 = True  #126 (line in Coconut source)







            if _coconut_match_check_0:  #126 (line in Coconut source)

                    return _coconut_tail_call_of(ResourceVanished)()  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], InterruptedError)):  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
                if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0]  #127 (line in Coconut source)
                    _coconut_match_temp_50 = InterruptedError  #127 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_49, _coconut_match_temp_50)):  #127 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_50, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_50)  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
                if _coconut_match_check_0:  #127 (line in Coconut source)
                    _coconut_match_check_0 = False  #127 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #127 (line in Coconut source)
                        if _coconut_match_temp_51:  #127 (line in Coconut source)
                            _coconut_match_temp_52 = (_coconut_tuple_len(_coconut_match_temp_49) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_49, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_49) <= _coconut.len(_coconut.getattr(_coconut_match_temp_49, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_49, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_49, i) == _coconut.getattr(_coconut_match_temp_49, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_49, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_49, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_49) == 0  #127 (line in Coconut source)
                            if _coconut_match_temp_52:  #127 (line in Coconut source)
                                _coconut_match_check_0 = True  #127 (line in Coconut source)

                    if not _coconut_match_check_0:  #127 (line in Coconut source)
                        if not _coconut_match_temp_51:  #127 (line in Coconut source)
                            if TYPE_CHECKING:  #127 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_49, InterruptedError)  #127 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_self_match(InterruptedError, _coconut_match_temp_49)  # type: _coconut.bool  #127 (line in Coconut source)
                            else:  #127 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_self_match(InterruptedError, _coconut_match_temp_49)  # type: _coconut.bool  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
                        if _coconut_match_check_0:  #127 (line in Coconut source)
                            _coconut_match_check_0 = False  #127 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #127 (line in Coconut source)
                                if _coconut_match_temp_53:  #127 (line in Coconut source)
                                    _coconut_match_check_0 = True  #127 (line in Coconut source)

                            if not _coconut_match_check_0:  #127 (line in Coconut source)
                                if not _coconut_match_temp_53:  #127 (line in Coconut source)
                                    _coconut_match_temp_54 = _coconut.getattr(InterruptedError, '__match_args__', ())  # type: _coconut.typing.Any  #127 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple):  #127 (line in Coconut source)
                                        raise _coconut.TypeError("InterruptedError.__match_args__ must be a tuple")  #127 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_54) < 0:  #127 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'InterruptedError' only supports %s)" % (_coconut.len(_coconut_match_temp_54),))  #127 (line in Coconut source)
                                    _coconut_match_check_0 = True  #127 (line in Coconut source)





            if _coconut_match_check_0:  #127 (line in Coconut source)

                    return _coconut_tail_call_of(Interrupted)()  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], TimeoutError)):  #128 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_temp_56 = TimeoutError  #128 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_55, _coconut_match_temp_56)):  #128 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut.getattr(_coconut_match_temp_56, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_56)  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #128 (line in Coconut source)
                        if _coconut_match_temp_57:  #128 (line in Coconut source)
                            _coconut_match_temp_58 = (_coconut_tuple_len(_coconut_match_temp_55) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_55, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_55) <= _coconut.len(_coconut.getattr(_coconut_match_temp_55, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_55, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_55, i) == _coconut.getattr(_coconut_match_temp_55, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_55, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_55, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_55) == 0  #128 (line in Coconut source)
                            if _coconut_match_temp_58:  #128 (line in Coconut source)
                                _coconut_match_check_0 = True  #128 (line in Coconut source)

                    if not _coconut_match_check_0:  #128 (line in Coconut source)
                        if not _coconut_match_temp_57:  #128 (line in Coconut source)
                            if TYPE_CHECKING:  #128 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_55, TimeoutError)  #128 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_self_match(TimeoutError, _coconut_match_temp_55)  # type: _coconut.bool  #128 (line in Coconut source)
                            else:  #128 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_self_match(TimeoutError, _coconut_match_temp_55)  # type: _coconut.bool  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                        if _coconut_match_check_0:  #128 (line in Coconut source)
                            _coconut_match_check_0 = False  #128 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #128 (line in Coconut source)
                                if _coconut_match_temp_59:  #128 (line in Coconut source)
                                    _coconut_match_check_0 = True  #128 (line in Coconut source)

                            if not _coconut_match_check_0:  #128 (line in Coconut source)
                                if not _coconut_match_temp_59:  #128 (line in Coconut source)
                                    _coconut_match_temp_60 = _coconut.getattr(TimeoutError, '__match_args__', ())  # type: _coconut.typing.Any  #128 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_60, _coconut.tuple):  #128 (line in Coconut source)
                                        raise _coconut.TypeError("TimeoutError.__match_args__ must be a tuple")  #128 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_60) < 0:  #128 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'TimeoutError' only supports %s)" % (_coconut.len(_coconut_match_temp_60),))  #128 (line in Coconut source)
                                    _coconut_match_check_0 = True  #128 (line in Coconut source)





            if _coconut_match_check_0:  #128 (line in Coconut source)

                    return _coconut_tail_call_of(TimeExpired)()  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                _coconut_match_check_0 = False  #129 (line in Coconut source)
                if not _coconut_match_check_0:  #129 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_62 = IsADirectoryError  #129 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_61, _coconut_match_temp_62)):  #129 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_62, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_62)  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
                    if _coconut_match_check_0:  #129 (line in Coconut source)
                        _coconut_match_check_0 = False  #129 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #129 (line in Coconut source)
                            if _coconut_match_temp_63:  #129 (line in Coconut source)
                                _coconut_match_temp_64 = (_coconut_tuple_len(_coconut_match_temp_61) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_61, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_61) <= _coconut.len(_coconut.getattr(_coconut_match_temp_61, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_61, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_61, i) == _coconut.getattr(_coconut_match_temp_61, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_61, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_61, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_61) == 0  #129 (line in Coconut source)
                                if _coconut_match_temp_64:  #129 (line in Coconut source)
                                    _coconut_match_check_0 = True  #129 (line in Coconut source)

                        if not _coconut_match_check_0:  #129 (line in Coconut source)
                            if not _coconut_match_temp_63:  #129 (line in Coconut source)
                                if TYPE_CHECKING:  #129 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_61, IsADirectoryError)  #129 (line in Coconut source)
                                    _coconut_match_temp_65 = _coconut_self_match(IsADirectoryError, _coconut_match_temp_61)  # type: _coconut.bool  #129 (line in Coconut source)
                                else:  #129 (line in Coconut source)
                                    _coconut_match_temp_65 = _coconut_self_match(IsADirectoryError, _coconut_match_temp_61)  # type: _coconut.bool  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                            if _coconut_match_check_0:  #129 (line in Coconut source)
                                _coconut_match_check_0 = False  #129 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #129 (line in Coconut source)
                                    if _coconut_match_temp_65:  #129 (line in Coconut source)
                                        _coconut_match_check_0 = True  #129 (line in Coconut source)

                                if not _coconut_match_check_0:  #129 (line in Coconut source)
                                    if not _coconut_match_temp_65:  #129 (line in Coconut source)
                                        _coconut_match_temp_66 = _coconut.getattr(IsADirectoryError, '__match_args__', ())  # type: _coconut.typing.Any  #129 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple):  #129 (line in Coconut source)
                                            raise _coconut.TypeError("IsADirectoryError.__match_args__ must be a tuple")  #129 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_66) < 0:  #129 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'IsADirectoryError' only supports %s)" % (_coconut.len(_coconut_match_temp_66),))  #129 (line in Coconut source)
                                        _coconut_match_check_0 = True  #129 (line in Coconut source)





                if not _coconut_match_check_0:  #129 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_68 = NotADirectoryError  #129 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_67, _coconut_match_temp_68)):  #129 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut.getattr(_coconut_match_temp_68, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_68)  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
                    if _coconut_match_check_0:  #129 (line in Coconut source)
                        _coconut_match_check_0 = False  #129 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #129 (line in Coconut source)
                            if _coconut_match_temp_69:  #129 (line in Coconut source)
                                _coconut_match_temp_70 = (_coconut_tuple_len(_coconut_match_temp_67) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_67, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_67) <= _coconut.len(_coconut.getattr(_coconut_match_temp_67, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_67, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_67, i) == _coconut.getattr(_coconut_match_temp_67, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_67, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_67, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_67) == 0  #129 (line in Coconut source)
                                if _coconut_match_temp_70:  #129 (line in Coconut source)
                                    _coconut_match_check_0 = True  #129 (line in Coconut source)

                        if not _coconut_match_check_0:  #129 (line in Coconut source)
                            if not _coconut_match_temp_69:  #129 (line in Coconut source)
                                if TYPE_CHECKING:  #129 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_67, NotADirectoryError)  #129 (line in Coconut source)
                                    _coconut_match_temp_71 = _coconut_self_match(NotADirectoryError, _coconut_match_temp_67)  # type: _coconut.bool  #129 (line in Coconut source)
                                else:  #129 (line in Coconut source)
                                    _coconut_match_temp_71 = _coconut_self_match(NotADirectoryError, _coconut_match_temp_67)  # type: _coconut.bool  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                            if _coconut_match_check_0:  #129 (line in Coconut source)
                                _coconut_match_check_0 = False  #129 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #129 (line in Coconut source)
                                    if _coconut_match_temp_71:  #129 (line in Coconut source)
                                        _coconut_match_check_0 = True  #129 (line in Coconut source)

                                if not _coconut_match_check_0:  #129 (line in Coconut source)
                                    if not _coconut_match_temp_71:  #129 (line in Coconut source)
                                        _coconut_match_temp_72 = _coconut.getattr(NotADirectoryError, '__match_args__', ())  # type: _coconut.typing.Any  #129 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_72, _coconut.tuple):  #129 (line in Coconut source)
                                            raise _coconut.TypeError("NotADirectoryError.__match_args__ must be a tuple")  #129 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_72) < 0:  #129 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'NotADirectoryError' only supports %s)" % (_coconut.len(_coconut_match_temp_72),))  #129 (line in Coconut source)
                                        _coconut_match_check_0 = True  #129 (line in Coconut source)







            if _coconut_match_check_0:  #129 (line in Coconut source)

                    return _coconut_tail_call_of(InappropriateType)()  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #130 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                e = _coconut_sentinel  #130 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #130 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_73  #130 (line in Coconut source)
                _coconut_match_temp_74 = OSError  #130 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_73, _coconut_match_temp_74)):  #130 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                _coconut_match_check_0 = False  #130 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #130 (line in Coconut source)
                    if _coconut_match_temp_75:  #130 (line in Coconut source)
                        _coconut_match_temp_76 = (_coconut_tuple_len(_coconut_match_temp_73) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_73, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_73) <= _coconut.len(_coconut.getattr(_coconut_match_temp_73, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_73, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_73, i) == _coconut.getattr(_coconut_match_temp_73, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_73, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_73, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_73) == 0  #130 (line in Coconut source)
                        if _coconut_match_temp_76:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)

                if not _coconut_match_check_0:  #130 (line in Coconut source)
                    if not _coconut_match_temp_75:  #130 (line in Coconut source)
                        if TYPE_CHECKING:  #130 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_73, OSError)  #130 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_self_match(OSError, _coconut_match_temp_73)  # type: _coconut.bool  #130 (line in Coconut source)
                        else:  #130 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_self_match(OSError, _coconut_match_temp_73)  # type: _coconut.bool  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
                    if _coconut_match_check_0:  #130 (line in Coconut source)
                        _coconut_match_check_0 = False  #130 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #130 (line in Coconut source)
                            if _coconut_match_temp_77:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)

                        if not _coconut_match_check_0:  #130 (line in Coconut source)
                            if not _coconut_match_temp_77:  #130 (line in Coconut source)
                                _coconut_match_temp_78 = _coconut.getattr(OSError, '__match_args__', ())  # type: _coconut.typing.Any  #130 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_78, _coconut.tuple):  #130 (line in Coconut source)
                                    raise _coconut.TypeError("OSError.__match_args__ must be a tuple")  #130 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_78) < 0:  #130 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'OSError' only supports %s)" % (_coconut.len(_coconut_match_temp_78),))  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)




            if _coconut_match_check_0:  #130 (line in Coconut source)
                if _coconut_match_set_name_e is not _coconut_sentinel:  #130 (line in Coconut source)
                    e = _coconut_match_set_name_e  #130 (line in Coconut source)
            if _coconut_match_check_0 and not (e.errno in _errno_types):  #130 (line in Coconut source)
                _coconut_match_check_0 = False  #130 (line in Coconut source)

            if _coconut_match_check_0:  #130 (line in Coconut source)

                    if TYPE_CHECKING:  #130 (line in Coconut source)
                        assert e.errno in _errno_types  #130 (line in Coconut source)
                    return _errno_types[e.errno]  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)

            if _coconut_match_check_0:  #131 (line in Coconut source)

                    return _coconut_tail_call_of(OtherError)()  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ioeGetErrorType:', _coconut_match_args)  #115 (line in Coconut source)




def _description(e: BaseException) -> str:  #134 (line in Coconut source)
    """The description of e: its strerror, or the message it was made with."""  #135 (line in Coconut source)
    return (e.strerror if (isinstance)(e, OSError) and e.strerror is not None else str(e.args[0]) if e.args else "")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_description)  #134 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def ioeGetErrorString(e: BaseException) -> str:  #143 (line in Coconut source)
    """
    ioeGetErrorString :: IOError -> String
    -- the description of a user error, or else the error type
    """  #147 (line in Coconut source)
    if (isinstance)(ioeGetErrorType(e), UserError):  #148 (line in Coconut source)
        return _coconut_tail_call_of(_description)(e)  #148 (line in Coconut source)
    return str(ioeGetErrorType(e))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetErrorString)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def ioeGetLocation(e: BaseException) -> str:  #151 (line in Coconut source)
    """
    ioeGetLocation :: IOError -> String
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(vars(e).get)("ioe_location", "")  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetLocation)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def ioeGetHandle(e: BaseException) -> Maybe[T.Any]:  #158 (line in Coconut source)
    """
    ioeGetHandle :: IOError -> Maybe Handle
    """  #161 (line in Coconut source)
    if (h := vars(e).get("ioe_handle")) is not None:  #162 (line in Coconut source)
        return _coconut_tail_call_of(Just)(h)  #162 (line in Coconut source)
    return nothing  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetHandle)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def ioeGetFileName(e: BaseException) -> Maybe[str]:  #165 (line in Coconut source)
    """
    ioeGetFileName :: IOError -> Maybe FilePath
    """  #168 (line in Coconut source)
    if (isinstance)(e, OSError) and e.filename is not None:  #169 (line in Coconut source)
        return _coconut_tail_call_of(Just)(e.filename)  #169 (line in Coconut source)
    return nothing  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetFileName)  #165 (line in Coconut source)


def _from_maybe(m: Maybe[T.Any]) -> T.Any:  #172 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #172 (line in Coconut source)


def _make(t: IOErrorType, location: str, description: str, handle: T.Any, filename: _coconut.typing.Optional[str],) -> OSError:  #175 (line in Coconut source)
    """A new IOError, of the OSError class that matches t."""  #182 (line in Coconut source)
    cls = _UserIOError if (isinstance)(t, UserError) else _EOFIOError if (isinstance)(t, EOF) else OSError  #183 (line in Coconut source)
    code = _errnos.get(type(t).__name__) if cls is OSError else None  #184 (line in Coconut source)
    err = cls(code, description, filename) if code is not None or filename is not None else cls(description)  #185 (line in Coconut source)
    vars(err).update(ioe_type=t, ioe_location=location, ioe_handle=handle)  # NOQA (initializing a new exception)  #186 (line in Coconut source)
    return err  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make)  #175 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _eof_error(location: str, handle: T.Any) -> OSError:  #190 (line in Coconut source)
    """The IOError for reading past the end of handle, as in GHC ("<stdin>: hGetLine: end of file")."""  #191 (line in Coconut source)
    return _coconut_tail_call_of(_make)(EOF(), location, "", handle, None)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eof_error)  #190 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def mkIOError(t: IOErrorType, location: str, handle: Maybe[T.Any], filename: Maybe[str]) -> OSError:  #195 (line in Coconut source)
    """
    mkIOError :: IOErrorType -> String -> Maybe Handle -> Maybe FilePath -> IOError
    -- e.g. mkIOError(doesNotExistErrorType, "loadConfig", nothing, Just("app.cfg"))
    --  is a FileNotFoundError
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_make)(t, location, "", _from_maybe(handle), _from_maybe(filename))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkIOError)  #195 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _rebuilt(e: BaseException, **changes: T.Any) -> OSError:  #204 (line in Coconut source)
    """A copy of e (as an IOError) with some of its parts changed."""  #205 (line in Coconut source)
    return _coconut_tail_call_of(_make)(changes.get("t", ioeGetErrorType(e)), changes.get("location", ioeGetLocation(e)), changes.get("description", _description(e)), changes.get("handle", _from_maybe(ioeGetHandle(e))), changes.get("filename", _from_maybe(ioeGetFileName(e))))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuilt)  #204 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def ioeSetErrorType(e: BaseException, t: IOErrorType) -> OSError:  #215 (line in Coconut source)
    """
    ioeSetErrorType :: IOError -> IOErrorType -> IOError
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, t=t)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetErrorType)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def ioeSetErrorString(e: BaseException, description: str) -> OSError:  #222 (line in Coconut source)
    """
    ioeSetErrorString :: IOError -> String -> IOError
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, description=description)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetErrorString)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def ioeSetLocation(e: BaseException, location: str) -> OSError:  #229 (line in Coconut source)
    """
    ioeSetLocation :: IOError -> String -> IOError
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, location=location)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetLocation)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def ioeSetHandle(e: BaseException, handle: T.Any) -> OSError:  #236 (line in Coconut source)
    """
    ioeSetHandle :: IOError -> Handle -> IOError
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, handle=handle)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetHandle)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def ioeSetFileName(e: BaseException, filename: str) -> OSError:  #243 (line in Coconut source)
    """
    ioeSetFileName :: IOError -> FilePath -> IOError
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, filename=filename)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetFileName)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def annotateIOError(e: BaseException, location: str, handle: Maybe[T.Any], filename: Maybe[str]) -> OSError:  #250 (line in Coconut source)
    """
    annotateIOError :: IOError -> String -> Maybe Handle -> Maybe FilePath -> IOError
    -- sets the location, and the handle and file name if e has none
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, location=location, handle=_from_maybe(ioeGetHandle(e)) or _from_maybe(handle), filename=_from_maybe(ioeGetFileName(e)) or _from_maybe(filename))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateIOError)  #250 (line in Coconut source)


def _show_ioerror(e: BaseException) -> str:  #263 (line in Coconut source)
    """IOErrors are shown as in GHC: "file: location: error type (description)"."""  #264 (line in Coconut source)
    return "".join(["{_coconut_format_0}: ".format(_coconut_format_0=(name)) if (name := _from_maybe(ioeGetFileName(e))) is not None else "{_coconut_format_0}: ".format(_coconut_format_0=(getattr(handle, 'name', handle))) if (handle := _from_maybe(ioeGetHandle(e))) is not None else "", "{_coconut_format_0}: ".format(_coconut_format_0=(loc)) if (loc := ioeGetLocation(e)) else "", str(ioeGetErrorType(e)), " ({_coconut_format_0})".format(_coconut_format_0=(desc)) if (desc := _description(e)) else ""])  #265 (line in Coconut source)


# The error types and their predicates:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_ioerror)  #263 (line in Coconut source)


alreadyExistsErrorType: IOErrorType = AlreadyExists()  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)
doesNotExistErrorType: IOErrorType = NoSuchThing()  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)
alreadyInUseErrorType: IOErrorType = ResourceBusy()  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)
fullErrorType: IOErrorType = ResourceExhausted()  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)
eofErrorType: IOErrorType = EOF()  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #281 (line in Coconut source)
illegalOperationErrorType: IOErrorType = IllegalOperation()  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #282 (line in Coconut source)
permissionErrorType: IOErrorType = PermissionDenied()  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)
userErrorType: IOErrorType = UserError()  #284 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #284 (line in Coconut source)
resourceVanishedErrorType: IOErrorType = ResourceVanished()  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)

isAlreadyExistsErrorType = _coconut_complex_partial(isinstance, {1: AlreadyExists}, 2, ())  #287 (line in Coconut source)
isDoesNotExistErrorType = _coconut_complex_partial(isinstance, {1: NoSuchThing}, 2, ())  #288 (line in Coconut source)
isAlreadyInUseErrorType = _coconut_complex_partial(isinstance, {1: ResourceBusy}, 2, ())  #289 (line in Coconut source)
isFullErrorType = _coconut_complex_partial(isinstance, {1: ResourceExhausted}, 2, ())  #290 (line in Coconut source)
isEOFErrorType = _coconut_complex_partial(isinstance, {1: EOF}, 2, ())  #291 (line in Coconut source)
isIllegalOperationErrorType = _coconut_complex_partial(isinstance, {1: IllegalOperation}, 2, ())  #292 (line in Coconut source)
isPermissionErrorType = _coconut_complex_partial(isinstance, {1: PermissionDenied}, 2, ())  #293 (line in Coconut source)
isUserErrorType = _coconut_complex_partial(isinstance, {1: UserError}, 2, ())  #294 (line in Coconut source)
isResourceVanishedErrorType = _coconut_complex_partial(isinstance, {1: ResourceVanished}, 2, ())  #295 (line in Coconut source)

isAlreadyExistsError = _coconut_base_compose(ioeGetErrorType, (isAlreadyExistsErrorType, 0, False))  #297 (line in Coconut source)
isDoesNotExistError = _coconut_base_compose(ioeGetErrorType, (isDoesNotExistErrorType, 0, False))  #298 (line in Coconut source)
isAlreadyInUseError = _coconut_base_compose(ioeGetErrorType, (isAlreadyInUseErrorType, 0, False))  #299 (line in Coconut source)
isFullError = _coconut_base_compose(ioeGetErrorType, (isFullErrorType, 0, False))  #300 (line in Coconut source)
isEOFError = _coconut_base_compose(ioeGetErrorType, (isEOFErrorType, 0, False))  #301 (line in Coconut source)
isIllegalOperation = _coconut_base_compose(ioeGetErrorType, (isIllegalOperationErrorType, 0, False))  #302 (line in Coconut source)
isPermissionError = _coconut_base_compose(ioeGetErrorType, (isPermissionErrorType, 0, False))  #303 (line in Coconut source)
isUserError = _coconut_base_compose(ioeGetErrorType, (isUserErrorType, 0, False))  #304 (line in Coconut source)
isResourceVanishedError = _coconut_base_compose(ioeGetErrorType, (isResourceVanishedErrorType, 0, False))  #305 (line in Coconut source)
