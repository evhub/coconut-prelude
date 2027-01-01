#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd2be3a8

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/System/Console/CmdArgs/Verbosity.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Verbosity (from the cmdargs package): how much a
program says, which is a setting of the whole program.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from prelude.base.deriving import Bounded  #6 (line in Coconut source)
from prelude.base.deriving import Enum  #6 (line in Coconut source)
from prelude.base.deriving import Eq  #6 (line in Coconut source)
from prelude.base.deriving import Ord  #6 (line in Coconut source)
from prelude.base.deriving import Read  #6 (line in Coconut source)
from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #7 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Control.Monad import when  #9 (line in Coconut source)
from prelude.Data.IORef import IORef  #10 (line in Coconut source)
from prelude.Data.IORef import newIORef  #10 (line in Coconut source)
from prelude.Data.IORef import readIORef  #10 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #10 (line in Coconut source)


@deriving(Eq, Ord, Bounded, Enum, Read)  #13 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Verbosity'))  #14 (line in Coconut source)
class _coconut_union_Verbosity(_coconut.union_base):  #14 (line in Coconut source)
    """
    data Verbosity
        = Quiet  -- only essential messages, such as errors
        | Normal -- normal messages, such as errors and warnings
        | Loud   -- lots of messages, such as status updates
    """  #20 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Quiet], _coconut.typing.Type[Normal], _coconut.typing.Type[Loud]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Verbosity]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('Quiet', 'Normal', 'Loud')  #14 (line in Coconut source)
class Quiet(_coconut_union_Verbosity, _coconut.collections.namedtuple("Quiet", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class Normal(_coconut_union_Verbosity, _coconut.collections.namedtuple("Normal", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class Loud(_coconut_union_Verbosity, _coconut.collections.namedtuple("Loud", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)



if TYPE_CHECKING:  #14 (line in Coconut source)
    Verbosity: _coconut.typing.TypeAlias = Quiet | Normal | Loud  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_Verbosity.__union_variants__ = (Quiet, Normal, Loud)  #14 (line in Coconut source)
    _coconut_union_Verbosity.__union__ = _coconut_union_Verbosity  #14 (line in Coconut source)
    Verbosity = _coconut_union_Verbosity  #14 (line in Coconut source)

_verbosity: IORef[Verbosity] = unsafePerformIO(newIORef(Normal()))  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def setVerbosity(verbosity: Verbosity) -> IO[Unit]:  #30 (line in Coconut source)
    """
    setVerbosity :: Verbosity -> IO ()
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(_verbosity, verbosity)  #34 (line in Coconut source)


#: getVerbosity :: IO Verbosity
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setVerbosity)  #30 (line in Coconut source)


getVerbosity: IO[Verbosity] = readIORef(_verbosity)  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

#: isNormal :: IO Bool -- at least Normal
isNormal: IO[bool] = getVerbosity.__fmap__(_coconut_complex_partial(_coconut.operator.ne, {1: Quiet()}, 2, ()))  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)

#: isLoud :: IO Bool
isLoud: IO[bool] = getVerbosity.__fmap__(_coconut_complex_partial(_coconut.operator.eq, {1: Loud()}, 2, ()))  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def whenNormal(io: IO[Unit]) -> IO[Unit]:  #47 (line in Coconut source)
    """
    whenNormal :: IO () -> IO ()
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(isNormal.__bind__)(_coconut_complex_partial(when, {1: io}, 2, ()))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenNormal)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def whenLoud(io: IO[Unit]) -> IO[Unit]:  #54 (line in Coconut source)
    """
    whenLoud :: IO () -> IO ()
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(isLoud.__bind__)(_coconut_complex_partial(when, {1: io}, 2, ()))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenLoud)  #54 (line in Coconut source)


__all__ = [  #61 (line in Coconut source)
    "Verbosity",  #62 (line in Coconut source)
    "Quiet",  #63 (line in Coconut source)
    "Normal",  #64 (line in Coconut source)
    "Loud",  #65 (line in Coconut source)
    "setVerbosity",  #66 (line in Coconut source)
    "getVerbosity",  #67 (line in Coconut source)
    "isNormal",  #68 (line in Coconut source)
    "isLoud",  #69 (line in Coconut source)
    "whenNormal",  #70 (line in Coconut source)
    "whenLoud"]  #71 (line in Coconut source)
