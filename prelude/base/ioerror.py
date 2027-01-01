#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa67f4d19

# Compiled with Coconut version 3.4.0-post_dev140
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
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
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IOErrorType]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('AlreadyExists', 'NoSuchThing', 'ResourceBusy', 'ResourceExhausted', 'EOF', 'IllegalOperation', 'PermissionDenied', 'UserError', 'UnsatisfiedConstraints', 'SystemFailure', 'ProtocolError', 'OtherError', 'InvalidArgument', 'InappropriateType', 'HardwareFault', 'UnsupportedOperation', 'TimeExpired', 'ResourceVanished', 'Interrupted')  #30 (line in Coconut source)

    def __show__(self: IOErrorType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _type_names[type(self).__name__]  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __str__(self: IOErrorType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IOErrorType = _coconut.class_named(_coconut_py_str('IOErrorType'))(_coconut_union_IOErrorType)  #30 (line in Coconut source)
class AlreadyExists(_coconut_union_IOErrorType, _coconut.collections.namedtuple("AlreadyExists", ()), _coconut.union_variant):  #35 (line in Coconut source)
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

class NoSuchThing(_coconut_union_IOErrorType, _coconut.collections.namedtuple("NoSuchThing", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    IOErrorType: _coconut.typing.TypeAlias = AlreadyExists | NoSuchThing | ResourceBusy | ResourceExhausted | EOF | IllegalOperation | PermissionDenied | UserError | UnsatisfiedConstraints | SystemFailure | ProtocolError | OtherError | InvalidArgument | InappropriateType | HardwareFault | UnsupportedOperation | TimeExpired | ResourceVanished | Interrupted  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_IOErrorType.__union_variants__ = (AlreadyExists, NoSuchThing, ResourceBusy, ResourceExhausted, EOF, IllegalOperation, PermissionDenied, UserError, UnsatisfiedConstraints, SystemFailure, ProtocolError, OtherError, InvalidArgument, InappropriateType, HardwareFault, UnsupportedOperation, TimeExpired, ResourceVanished, Interrupted)  #30 (line in Coconut source)
    _coconut_union_IOErrorType.__union__ = _coconut_union_IOErrorType  #30 (line in Coconut source)
    IOErrorType = _coconut_union_IOErrorType  #30 (line in Coconut source)

_type_names: T.Dict[str, str] = {  #61 (line in Coconut source)
    "AlreadyExists": "already exists",  #62 (line in Coconut source)
    "NoSuchThing": "does not exist",  #63 (line in Coconut source)
    "ResourceBusy": "resource busy",  #64 (line in Coconut source)
    "ResourceExhausted": "resource exhausted",  #65 (line in Coconut source)
    "EOF": "end of file",  #66 (line in Coconut source)
    "IllegalOperation": "illegal operation",  #67 (line in Coconut source)
    "PermissionDenied": "permission denied",  #68 (line in Coconut source)
    "UserError": "user error",  #69 (line in Coconut source)
    "UnsatisfiedConstraints": "unsatisfied constraints",  #70 (line in Coconut source)
    "SystemFailure": "system error",  #71 (line in Coconut source)
    "ProtocolError": "protocol error",  #72 (line in Coconut source)
    "OtherError": "failed",  #73 (line in Coconut source)
    "InvalidArgument": "invalid argument",  #74 (line in Coconut source)
    "InappropriateType": "inappropriate type",  #75 (line in Coconut source)
    "HardwareFault": "hardware fault",  #76 (line in Coconut source)
    "UnsupportedOperation": "unsupported operation",  #77 (line in Coconut source)
    "TimeExpired": "timeout",  #78 (line in Coconut source)
    "ResourceVanished": "resource vanished",  #79 (line in Coconut source)
    "Interrupted": "interrupted"}  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: the errno each IOErrorType gets when the prelude makes an IOError of it,
#: so that the OSError is of the matching class (FileNotFoundError, ...)
_errnos: T.Dict[str, int] = {  #85 (line in Coconut source)
    "AlreadyExists": _errno.EEXIST,  #86 (line in Coconut source)
    "NoSuchThing": _errno.ENOENT,  #87 (line in Coconut source)
    "ResourceBusy": _errno.EBUSY,  #88 (line in Coconut source)
    "ResourceExhausted": _errno.ENOSPC,  #89 (line in Coconut source)
    "PermissionDenied": _errno.EACCES,  #90 (line in Coconut source)
    "InvalidArgument": _errno.EINVAL,  #91 (line in Coconut source)
    "UnsupportedOperation": _errno.EOPNOTSUPP,  #92 (line in Coconut source)
    "TimeExpired": _errno.ETIMEDOUT,  #93 (line in Coconut source)
    "ResourceVanished": _errno.EPIPE,  #94 (line in Coconut source)
    "Interrupted": _errno.EINTR,  #95 (line in Coconut source)
    "HardwareFault": _errno.EIO}  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

#: the IOErrorType of an OSError whose class doesn't decide it, by errno
_errno_types: T.Dict[int, IOErrorType] = {  #100 (line in Coconut source)
    _errno.EBUSY: ResourceBusy(),  #101 (line in Coconut source)
    _errno.ENOSPC: ResourceExhausted(),  #102 (line in Coconut source)
    _errno.EDQUOT: ResourceExhausted(),  #103 (line in Coconut source)
    _errno.EMFILE: ResourceExhausted(),  #104 (line in Coconut source)
    _errno.ENOMEM: ResourceExhausted(),  #105 (line in Coconut source)
    _errno.EINVAL: InvalidArgument(),  #106 (line in Coconut source)
    _errno.EOPNOTSUPP: UnsupportedOperation(),  #107 (line in Coconut source)
    _errno.EIO: HardwareFault(),  #108 (line in Coconut source)
    _errno.EBADF: InvalidArgument(),  #109 (line in Coconut source)
    _errno.EROFS: PermissionDenied(),  #110 (line in Coconut source)
    _errno.EPROTO: ProtocolError()}  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    def ioeGetErrorType(e: BaseException) -> IOErrorType:  #115 (line in Coconut source)
        """
    ioeGetErrorType :: IOError -> IOErrorType
    """  #115 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _UserIOError, '_UserIOError', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EOFError, 'EOFError', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, FileExistsError, 'FileExistsError', 0)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, FileNotFoundError, 'FileNotFoundError', 0)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PermissionError, 'PermissionError', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BrokenPipeError, 'BrokenPipeError', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ConnectionResetError, 'ConnectionResetError', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ConnectionAbortedError, 'ConnectionAbortedError', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, InterruptedError, 'InterruptedError', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, TimeoutError, 'TimeoutError', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, IsADirectoryError, 'IsADirectoryError', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, NotADirectoryError, 'NotADirectoryError', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, OSError, 'OSError', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        if "ioe_type" in vars(e):  #120 (line in Coconut source)
            return vars(e)["ioe_type"]  #120 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_UserIOError, _coconut.typing.cast(_UserIOError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_0):  #121 (line in Coconut source)
            return UserError()  #121 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EOFError, _coconut.typing.cast(EOFError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_1):  #122 (line in Coconut source)
            return EOF()  #122 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(FileExistsError, _coconut.typing.cast(FileExistsError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_2):  #123 (line in Coconut source)
            return AlreadyExists()  #123 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(FileNotFoundError, _coconut.typing.cast(FileNotFoundError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_3):  #124 (line in Coconut source)
            return NoSuchThing()  #124 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(PermissionError, _coconut.typing.cast(PermissionError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #125 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_4):  #125 (line in Coconut source)
            return PermissionDenied()  #125 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(BrokenPipeError, _coconut.typing.cast(BrokenPipeError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(ConnectionResetError, _coconut.typing.cast(ConnectionResetError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(ConnectionAbortedError, _coconut.typing.cast(ConnectionAbortedError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        if (_coconut.is_instance(e, _coconut_case_instance_5) or _coconut.is_instance(e, _coconut_case_instance_6) or _coconut.is_instance(e, _coconut_case_instance_7)):  #128 (line in Coconut source)
            return ResourceVanished()  #128 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(InterruptedError, _coconut.typing.cast(InterruptedError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_8):  #129 (line in Coconut source)
            return Interrupted()  #129 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(TimeoutError, _coconut.typing.cast(TimeoutError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_9):  #130 (line in Coconut source)
            return TimeExpired()  #130 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(IsADirectoryError, _coconut.typing.cast(IsADirectoryError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(NotADirectoryError, _coconut.typing.cast(NotADirectoryError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        if (_coconut.is_instance(e, _coconut_case_instance_10) or _coconut.is_instance(e, _coconut_case_instance_11)):  #131 (line in Coconut source)
            return InappropriateType()  #131 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(OSError, _coconut.typing.cast(OSError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_12):  #132 (line in Coconut source)
            _coconut_case_e_0 = e  #132 (line in Coconut source)
            if _coconut_case_e_0.errno in _errno_types:  #132 (line in Coconut source)
                return _errno_types[_coconut_case_e_0.errno]  #132 (line in Coconut source)
        return OtherError()  #133 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'BaseException', "return": 'IOErrorType'})  #115 (line in Coconut source)
    def ioeGetErrorType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """
    ioeGetErrorType :: IOError -> IOErrorType
    """  #115 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #120 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_0  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                e = _coconut_match_set_name_e  #120 (line in Coconut source)
                if "ioe_type" in vars(e):  #120 (line in Coconut source)

                    return vars(e)["ioe_type"]  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_0 = False  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _UserIOError):  #121 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, _UserIOError, '_UserIOError', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #121 (line in Coconut source)
                        _coconut_match_check_0 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, _UserIOError, '_UserIOError', 0, ())  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)

                return UserError()  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, EOFError):  #122 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, EOFError, 'EOFError', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #122 (line in Coconut source)
                        _coconut_match_check_0 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, EOFError, 'EOFError', 0, ())  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)

                return EOF()  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, FileExistsError):  #123 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, FileExistsError, 'FileExistsError', 0)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #123 (line in Coconut source)
                        _coconut_match_check_0 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, FileExistsError, 'FileExistsError', 0, ())  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)

                return AlreadyExists()  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, FileNotFoundError):  #124 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, FileNotFoundError, 'FileNotFoundError', 0)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #124 (line in Coconut source)
                        _coconut_match_check_0 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, FileNotFoundError, 'FileNotFoundError', 0, ())  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)

                return NoSuchThing()  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, PermissionError):  #125 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, PermissionError, 'PermissionError', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #125 (line in Coconut source)
                        _coconut_match_check_0 = None  #125 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, PermissionError, 'PermissionError', 0, ())  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)

                return PermissionDenied()  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                _coconut_match_check_0 = False  #126 (line in Coconut source)
                if not _coconut_match_check_0:  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, BrokenPipeError):  #126 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, BrokenPipeError, 'BrokenPipeError', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)

                if not _coconut_match_check_0:  #126 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, ConnectionResetError):  #126 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, ConnectionResetError, 'ConnectionResetError', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)

                if not _coconut_match_check_0:  #126 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_11  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, ConnectionAbortedError):  #126 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, ConnectionAbortedError, 'ConnectionAbortedError', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)

            if _coconut_match_check_0:  #126 (line in Coconut source)

                return ResourceVanished()  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, InterruptedError):  #129 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, InterruptedError, 'InterruptedError', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #129 (line in Coconut source)
                        _coconut_match_check_0 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, InterruptedError, 'InterruptedError', 0, ())  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)

                return Interrupted()  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TimeoutError):  #130 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, TimeoutError, 'TimeoutError', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #130 (line in Coconut source)
                        _coconut_match_check_0 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, TimeoutError, 'TimeoutError', 0, ())  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)

                return TimeExpired()  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                _coconut_match_check_0 = False  #131 (line in Coconut source)
                if not _coconut_match_check_0:  #131 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, IsADirectoryError):  #131 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, IsADirectoryError, 'IsADirectoryError', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)

                if not _coconut_match_check_0:  #131 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21  #131 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, NotADirectoryError):  #131 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, NotADirectoryError, 'NotADirectoryError', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)

            if _coconut_match_check_0:  #131 (line in Coconut source)

                return InappropriateType()  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, OSError):  #132 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_25  #132 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, OSError, 'OSError', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #132 (line in Coconut source)
                        _coconut_match_check_0 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, OSError, 'OSError', 0, ())  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                e = _coconut_match_set_name_e  #132 (line in Coconut source)
                if e.errno in _errno_types:  #132 (line in Coconut source)

                    return _errno_types[e.errno]  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)

                return OtherError()  #133 (line in Coconut source)



        if not _coconut_match_check_0:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ioeGetErrorType', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #115 (line in Coconut source)




def _description(e: BaseException) -> str:  #136 (line in Coconut source)
    """The description of e: its strerror, or the message it was made with."""  #137 (line in Coconut source)
    return (  #138 (line in Coconut source)
        e.strerror if (_coconut.isinstance)(e, OSError) and e.strerror is not None  #139 (line in Coconut source)
        else str(e.args[0]) if e.args  #140 (line in Coconut source)
        else "")  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_description)  #136 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def ioeGetErrorString(e: BaseException) -> str:  #145 (line in Coconut source)
    """
    ioeGetErrorString :: IOError -> String
    -- the description of a user error, or else the error type
    """  #149 (line in Coconut source)
    if (_coconut.isinstance)(ioeGetErrorType(e), UserError):  #152 (line in Coconut source)
        return _coconut_tail_call_of(_description)(e)  #151 (line in Coconut source)
    return str(ioeGetErrorType(e))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetErrorString)  #145 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def ioeGetLocation(e: BaseException) -> str:  #157 (line in Coconut source)
    """
    ioeGetLocation :: IOError -> String
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(vars(e).get)("ioe_location", "")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetLocation)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def ioeGetHandle(e: BaseException) -> Maybe[T.Any]:  #164 (line in Coconut source)
    """
    ioeGetHandle :: IOError -> Maybe Handle
    """  #167 (line in Coconut source)
    if (h := vars(e).get("ioe_handle")) is not None:  #168 (line in Coconut source)
        return _coconut_tail_call_of(Just)(h)  #168 (line in Coconut source)
    return nothing  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetHandle)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def ioeGetFileName(e: BaseException) -> Maybe[str]:  #171 (line in Coconut source)
    """
    ioeGetFileName :: IOError -> Maybe FilePath
    """  #174 (line in Coconut source)
    if (_coconut.isinstance)(e, OSError) and e.filename is not None:  #175 (line in Coconut source)
        return _coconut_tail_call_of(Just)(e.filename)  #175 (line in Coconut source)
    return nothing  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeGetFileName)  #171 (line in Coconut source)


def _from_maybe(m: Maybe[T.Any]) -> T.Any:  #178 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #178 (line in Coconut source)


def _make(  #181 (line in Coconut source)
    t: IOErrorType,  #182 (line in Coconut source)
    location: str,  #183 (line in Coconut source)
    description: str,  #184 (line in Coconut source)
    handle: T.Any,  #185 (line in Coconut source)
    filename: _coconut.typing.Optional[str]  #186 (line in Coconut source)
    ) -> OSError:  #187 (line in Coconut source)
    """A new IOError, of the OSError class that matches t."""  #188 (line in Coconut source)
    cls = (  #189 (line in Coconut source)
        _UserIOError  #190 (line in Coconut source)
        if (_coconut.isinstance)(t, UserError)  #191 (line in Coconut source)
        else _EOFIOError  #192 (line in Coconut source)
        if (_coconut.isinstance)(t, EOF)  #193 (line in Coconut source)
        else OSError)  #194 (line in Coconut source)
    code = _errnos.get(type(t).__name__) if cls is OSError else None  #196 (line in Coconut source)
    err = (  #197 (line in Coconut source)
        cls(code, description, filename)  #198 (line in Coconut source)
        if code is not None or filename is not None  #199 (line in Coconut source)
        else cls(description))  #200 (line in Coconut source)
    vars(err).update(ioe_type=t, ioe_location=location, ioe_handle=handle)  # NOQA (initializing a new exception)  #202 (line in Coconut source)
    return err  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make)  #181 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _eof_error(location: str, handle: T.Any) -> OSError:  #206 (line in Coconut source)
    """The IOError for reading past the end of handle, as in GHC ("<stdin>: hGetLine: end of file")."""  #207 (line in Coconut source)
    return _coconut_tail_call_of(_make)(EOF(), location, "", handle, None)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eof_error)  #206 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _closed_error(location: str, handle: T.Any) -> OSError:  #211 (line in Coconut source)
    """The IOError for using a closed handle."""  #212 (line in Coconut source)
    return _coconut_tail_call_of(_make)(IllegalOperation(), location, "handle is closed", handle, None)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed_error)  #211 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def mkIOError(  #216 (line in Coconut source)
    t: IOErrorType,  #217 (line in Coconut source)
    location: str,  #218 (line in Coconut source)
    handle: Maybe[T.Any],  #219 (line in Coconut source)
    filename: Maybe[str]  #220 (line in Coconut source)
    ) -> OSError:  #221 (line in Coconut source)
    """
    mkIOError :: IOErrorType -> String -> Maybe Handle -> Maybe FilePath -> IOError
    -- e.g. mkIOError(doesNotExistErrorType, "loadConfig", nothing, Just("app.cfg"))
    --  is a FileNotFoundError
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(_make)(t, location, "", _from_maybe(handle), _from_maybe(filename))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkIOError)  #216 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _rebuilt(e: BaseException, **changes: T.Any) -> OSError:  #230 (line in Coconut source)
    """A copy of e (as an IOError) with some of its parts changed."""  #231 (line in Coconut source)
    return _coconut_tail_call_of(_make)(  #232 (line in Coconut source)
        changes.get("t", ioeGetErrorType(e)),  #233 (line in Coconut source)
        changes.get("location", ioeGetLocation(e)),  #234 (line in Coconut source)
        changes.get("description", _description(e)),  #235 (line in Coconut source)
        changes.get("handle", _from_maybe(ioeGetHandle(e))),  #236 (line in Coconut source)
        changes.get("filename", _from_maybe(ioeGetFileName(e))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuilt)  #230 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def ioeSetErrorType(e: BaseException, t: IOErrorType) -> OSError:  #241 (line in Coconut source)
    """
    ioeSetErrorType :: IOError -> IOErrorType -> IOError
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, t=t)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetErrorType)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def ioeSetErrorString(e: BaseException, description: str) -> OSError:  #248 (line in Coconut source)
    """
    ioeSetErrorString :: IOError -> String -> IOError
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, description=description)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetErrorString)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def ioeSetLocation(e: BaseException, location: str) -> OSError:  #255 (line in Coconut source)
    """
    ioeSetLocation :: IOError -> String -> IOError
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, location=location)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetLocation)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def ioeSetHandle(e: BaseException, handle: T.Any) -> OSError:  #262 (line in Coconut source)
    """
    ioeSetHandle :: IOError -> Handle -> IOError
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, handle=handle)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetHandle)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def ioeSetFileName(e: BaseException, filename: str) -> OSError:  #269 (line in Coconut source)
    """
    ioeSetFileName :: IOError -> FilePath -> IOError
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(e, filename=filename)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioeSetFileName)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def annotateIOError(  #276 (line in Coconut source)
    e: BaseException,  #277 (line in Coconut source)
    location: str,  #278 (line in Coconut source)
    handle: Maybe[T.Any],  #279 (line in Coconut source)
    filename: Maybe[str]  #280 (line in Coconut source)
    ) -> OSError:  #281 (line in Coconut source)
    """
    annotateIOError :: IOError -> String -> Maybe Handle -> Maybe FilePath -> IOError
    -- sets the location, and the handle and file name if e has none
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_rebuilt)(  #286 (line in Coconut source)
        e,  #287 (line in Coconut source)
        location=location,  #288 (line in Coconut source)
        handle=_from_maybe(ioeGetHandle(e)) or _from_maybe(handle),  #289 (line in Coconut source)
        filename=_from_maybe(ioeGetFileName(e)) or _from_maybe(filename))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateIOError)  #276 (line in Coconut source)


def _show_ioerror(e: BaseException) -> str:  #294 (line in Coconut source)
    """IOErrors are shown as in GHC: "file: location: error type (description)"."""  #295 (line in Coconut source)
    return "".join([  #296 (line in Coconut source)
        f"{name}: " if (name := _from_maybe(ioeGetFileName(e))) is not None  #297 (line in Coconut source)
        else f"{getattr(handle, 'name', handle)}: " if (  #298 (line in Coconut source)
            handle := _from_maybe(ioeGetHandle(e))  #299 (line in Coconut source)
        ) is not None  #300 (line in Coconut source)
        else "",  #301 (line in Coconut source)
        f"{loc}: " if (loc := ioeGetLocation(e)) else "",  #302 (line in Coconut source)
        str(ioeGetErrorType(e)),  #303 (line in Coconut source)
        f" ({desc})" if (desc := _description(e)) else ""])  #304 (line in Coconut source)


# The error types and their predicates:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_ioerror)  #294 (line in Coconut source)


alreadyExistsErrorType: IOErrorType = AlreadyExists()  #310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #310 (line in Coconut source)
doesNotExistErrorType: IOErrorType = NoSuchThing()  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)
alreadyInUseErrorType: IOErrorType = ResourceBusy()  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #312 (line in Coconut source)
fullErrorType: IOErrorType = ResourceExhausted()  #313 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #313 (line in Coconut source)
eofErrorType: IOErrorType = EOF()  #314 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #314 (line in Coconut source)
illegalOperationErrorType: IOErrorType = IllegalOperation()  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)
permissionErrorType: IOErrorType = PermissionDenied()  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #316 (line in Coconut source)
userErrorType: IOErrorType = UserError()  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)
resourceVanishedErrorType: IOErrorType = ResourceVanished()  #318 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)

isAlreadyExistsErrorType = _coconut_complex_partial(isinstance, {1: AlreadyExists}, 2, ())  #320 (line in Coconut source)
isDoesNotExistErrorType = _coconut_complex_partial(isinstance, {1: NoSuchThing}, 2, ())  #321 (line in Coconut source)
isAlreadyInUseErrorType = _coconut_complex_partial(isinstance, {1: ResourceBusy}, 2, ())  #322 (line in Coconut source)
isFullErrorType = _coconut_complex_partial(isinstance, {1: ResourceExhausted}, 2, ())  #323 (line in Coconut source)
isEOFErrorType = _coconut_complex_partial(isinstance, {1: EOF}, 2, ())  #324 (line in Coconut source)
isIllegalOperationErrorType = _coconut_complex_partial(isinstance, {1: IllegalOperation}, 2, ())  #325 (line in Coconut source)
isPermissionErrorType = _coconut_complex_partial(isinstance, {1: PermissionDenied}, 2, ())  #326 (line in Coconut source)
isUserErrorType = _coconut_complex_partial(isinstance, {1: UserError}, 2, ())  #327 (line in Coconut source)
isResourceVanishedErrorType = _coconut_complex_partial(isinstance, {1: ResourceVanished}, 2, ())  #328 (line in Coconut source)

isAlreadyExistsError = _coconut_base_compose(ioeGetErrorType, (isAlreadyExistsErrorType, 0, False))  #330 (line in Coconut source)
isDoesNotExistError = _coconut_base_compose(ioeGetErrorType, (isDoesNotExistErrorType, 0, False))  #331 (line in Coconut source)
isAlreadyInUseError = _coconut_base_compose(ioeGetErrorType, (isAlreadyInUseErrorType, 0, False))  #332 (line in Coconut source)
isFullError = _coconut_base_compose(ioeGetErrorType, (isFullErrorType, 0, False))  #333 (line in Coconut source)
isEOFError = _coconut_base_compose(ioeGetErrorType, (isEOFErrorType, 0, False))  #334 (line in Coconut source)
isIllegalOperation = _coconut_base_compose(ioeGetErrorType, (isIllegalOperationErrorType, 0, False))  #335 (line in Coconut source)
isPermissionError = _coconut_base_compose(ioeGetErrorType, (isPermissionErrorType, 0, False))  #336 (line in Coconut source)
isUserError = _coconut_base_compose(ioeGetErrorType, (isUserErrorType, 0, False))  #337 (line in Coconut source)
isResourceVanishedError = _coconut_base_compose(ioeGetErrorType, (isResourceVanishedErrorType, 0, False))  #338 (line in Coconut source)
