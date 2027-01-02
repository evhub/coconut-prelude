#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x58bd277e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Foreign/RemotePtr.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.RemotePtr (the threepenny-gui package): pointers to things that are
somewhere else, such as in a browser. Each has a coupon, a str that the other
side knows it by, and once nothing here uses a pointer any more, its finalizers
can say so there.

    vendor = unIO(newVendor)
    ptr = unIO(newRemotePtr(unIO(newCoupon(vendor)), "something", vendor))
    unIO(lookup("0", vendor)) == Just(ptr)      # as long as something uses ptr
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
import weakref as _weakref  #13 (line in Coconut source)

from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.System.Mem.Weak import addFinalizer as _addFinalizer  #17 (line in Coconut source)


#: type Coupon = Text
if TYPE_CHECKING:  #21 (line in Coconut source)
    Coupon = _coconut.TypeAliasType("Coupon", 'str')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Coupon = _coconut_type_alias('Coupon', 'str', _coconut.globals())  #21 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
class Vendor(_coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    data Vendor a
    -- gives out coupons, and knows which pointer each one is for
    """  #28 (line in Coconut source)

    def __init__(self) -> None:  #30 (line in Coconut source)
        self.coupons: T.Any = _weakref.WeakValueDictionary()  # NOQA (initialization)  #31 (line in Coconut source)
        self.counter = iter(count())  # NOQA (initialization)  #32 (line in Coconut source)


    def __repr__(self) -> str:  #34 (line in Coconut source)
        return "<Vendor>"  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)
class RemotePtr(_coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
    """
    type RemotePtr a
    -- a value here for something on the other side
    """  #41 (line in Coconut source)

    def __init__(self, coupon: Coupon, value: _coconut_typevar_A_1, vendor: Vendor[_coconut_typevar_A_1]) -> None:  #43 (line in Coconut source)
        self.coupon = coupon  # NOQA (initialization)  #44 (line in Coconut source)
        self.value = value  # NOQA (initialization)  #45 (line in Coconut source)
        self.vendor = vendor  # NOQA (initialization)  #46 (line in Coconut source)
        self.reachable: T.Dict[int, T.Any] = {}  # NOQA (initialization)  #47 (line in Coconut source)
        vendor.coupons[coupon] = self  # NOQA (registering it)  #48 (line in Coconut source)


    def __repr__(self) -> str:  #50 (line in Coconut source)
        return f"<RemotePtr {self.coupon}>"  #50 (line in Coconut source)


    #: newVendor :: IO (Vendor a)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

newVendor: IO[Vendor[T.Any]] = IO(Vendor)  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def lookup(coupon: Coupon, vendor: Vendor[_coconut_typevar_A_2]) -> IO[Maybe[RemotePtr[_coconut_typevar_A_2]]]:  #57 (line in Coconut source)
    """
    lookup :: Coupon -> Vendor a -> IO (Maybe (RemotePtr a))
    -- Nothing if the pointer is gone, or was destroyed
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: vendor.coupons.get(coupon)).__fmap__)(  #62 (line in Coconut source)
        lambda ptr: Just(ptr) if ptr is not None else nothing)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #57 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def newCoupon(vendor: Vendor[T.Any]) -> IO[Coupon]:  #67 (line in Coconut source)
    """
    newCoupon :: Vendor a -> IO Coupon
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: str(next(vendor.counter)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCoupon)  #67 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def newRemotePtr(coupon: Coupon, value: _coconut_typevar_A_3, vendor: Vendor[_coconut_typevar_A_3]) -> IO[RemotePtr[_coconut_typevar_A_3]]:  #74 (line in Coconut source)
    """
    newRemotePtr :: Coupon -> a -> Vendor a -> IO (RemotePtr a)
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: RemotePtr(coupon, value, vendor))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newRemotePtr)  #74 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def withRemotePtr(ptr: RemotePtr[_coconut_typevar_A_4], func: _coconut.typing.Callable[[Coupon, _coconut_typevar_A_4], IO[_coconut_typevar_B_0]]) -> IO[_coconut_typevar_B_0]:  #81 (line in Coconut source)
    """
    withRemotePtr :: RemotePtr a -> (Coupon -> a -> IO b) -> IO b
    -- the pointer isn't finalized before this is done
    """  #85 (line in Coconut source)
    # (the function that's given x refers to ptr too, and so keeps it)
    return _coconut_tail_call_of(IO(lambda: (ptr.coupon, ptr.value)).__bind__(lambda found: func(*found)).__fmap__)(  #87 (line in Coconut source)
        lambda x: (ptr, x)[1])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRemotePtr)  #81 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def unprotectedGetCoupon(ptr: RemotePtr[T.Any]) -> IO[Coupon]:  #92 (line in Coconut source)
    """
    unprotectedGetCoupon :: RemotePtr a -> IO Coupon
    -- the pointer might be finalized while the coupon is still in use
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(ptr.coupon)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unprotectedGetCoupon)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def addFinalizer(ptr: RemotePtr[T.Any], finalizer: IO[T.Any]) -> IO[Unit]:  #100 (line in Coconut source)
    """
    addFinalizer :: RemotePtr a -> IO () -> IO ()
    -- it runs once nothing uses the pointer, in the middle of whatever is
    --  going on then, so it shouldn't wait for anything
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_addFinalizer)(ptr, finalizer)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addFinalizer)  #100 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def destroy(ptr: RemotePtr[T.Any]) -> IO[Unit]:  #109 (line in Coconut source)
    """
    destroy :: RemotePtr a -> IO ()
    -- its coupon isn't good for anything after this
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: ptr.vendor.coupons.pop(ptr.coupon, None)).__fmap__)(const(()))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroy)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def addReachable(parent: RemotePtr[T.Any], child: RemotePtr[T.Any]) -> IO[Unit]:  #117 (line in Coconut source)
    """
    addReachable :: RemotePtr a -> RemotePtr b -> IO ()
    -- keep child for as long as something uses parent
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: parent.reachable.setdefault(id(child), child)).__fmap__)(const(()))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addReachable)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def clearReachable(parent: RemotePtr[T.Any]) -> IO[Unit]:  #125 (line in Coconut source)
    """
    clearReachable :: RemotePtr a -> IO ()
    -- stop parent from keeping any others
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(IO(parent.reachable.clear).__fmap__)(const(()))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearReachable)  #125 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "RemotePtr",  #134 (line in Coconut source)
    "withRemotePtr",  #135 (line in Coconut source)
    "addFinalizer",  #136 (line in Coconut source)
    "destroy",  #137 (line in Coconut source)
    "addReachable",  #138 (line in Coconut source)
    "clearReachable",  #139 (line in Coconut source)
    "unprotectedGetCoupon",  #140 (line in Coconut source)
    "Coupon",  #141 (line in Coconut source)
    "newCoupon",  #142 (line in Coconut source)
    "Vendor",  #143 (line in Coconut source)
    "newVendor",  #144 (line in Coconut source)
    "lookup",  #145 (line in Coconut source)
    "newRemotePtr"]  #146 (line in Coconut source)
