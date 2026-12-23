#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa206be45

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/System/IO/Error/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Error.Lens: lenses onto the parts of an IOError, and prisms for its type.

    trying(exception(OSError) .. errorType .. _NoSuchThing, readFile("missing"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.ioerror import AlreadyExists  #9 (line in Coconut source)
from prelude.base.ioerror import NoSuchThing  #9 (line in Coconut source)
from prelude.base.ioerror import ResourceBusy  #9 (line in Coconut source)
from prelude.base.ioerror import ResourceExhausted  #9 (line in Coconut source)
from prelude.base.ioerror import EOF  #9 (line in Coconut source)
from prelude.base.ioerror import IllegalOperation  #9 (line in Coconut source)
from prelude.base.ioerror import PermissionDenied  #9 (line in Coconut source)
from prelude.base.ioerror import UserError  #9 (line in Coconut source)
from prelude.base.ioerror import UnsatisfiedConstraints  #9 (line in Coconut source)
from prelude.base.ioerror import SystemFailure  #9 (line in Coconut source)
from prelude.base.ioerror import ProtocolError  #9 (line in Coconut source)
from prelude.base.ioerror import OtherError  #9 (line in Coconut source)
from prelude.base.ioerror import InvalidArgument  #9 (line in Coconut source)
from prelude.base.ioerror import InappropriateType  #9 (line in Coconut source)
from prelude.base.ioerror import HardwareFault  #9 (line in Coconut source)
from prelude.base.ioerror import UnsupportedOperation  #9 (line in Coconut source)
from prelude.base.ioerror import TimeExpired  #9 (line in Coconut source)
from prelude.base.ioerror import ResourceVanished  #9 (line in Coconut source)
from prelude.base.ioerror import Interrupted  #9 (line in Coconut source)
from prelude.base.ioerror import ioeGetErrorType  #9 (line in Coconut source)
from prelude.base.ioerror import ioeGetLocation  #9 (line in Coconut source)
from prelude.base.ioerror import ioeGetHandle  #9 (line in Coconut source)
from prelude.base.ioerror import ioeGetFileName  #9 (line in Coconut source)
from prelude.base.ioerror import _description  #9 (line in Coconut source)
from prelude.base.ioerror import _from_maybe  #9 (line in Coconut source)
from prelude.base.ioerror import _rebuilt  #9 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #38 (line in Coconut source)
from prelude.Control.Lens.Prism import only  #39 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #40 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #40 (line in Coconut source)


#: errorType :: Lens' IOException IOErrorType
errorType: Lens = lens(ioeGetErrorType, lambda e, t: _rebuilt(e, t=t))  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: location :: Lens' IOException String
#: -- where the error happened
location: Lens = lens(ioeGetLocation, lambda e, s: _rebuilt(e, location=s))  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)

#: description :: Lens' IOException String
#: -- the error's own message
description: Lens = lens(_description, lambda e, s: _rebuilt(e, description=s))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)

#: handle :: Lens' IOException (Maybe Handle)
handle: Lens = lens(ioeGetHandle, lambda e, h: _rebuilt(e, handle=_from_maybe(h)))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

#: fileName :: Lens' IOException (Maybe FilePath)
fileName: Lens = lens(ioeGetFileName, lambda e, name: _rebuilt(e, filename=_from_maybe(name)))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _get_errno(e: T.Any) -> Maybe[int]:  #61 (line in Coconut source)
    if e.errno is None:  #61 (line in Coconut source)
        return nothing  #61 (line in Coconut source)
    return _coconut_tail_call_of(Just)(e.errno)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_errno)  #61 (line in Coconut source)


def _with_errno(e: T.Any, code: Maybe[int]) -> OSError:  #64 (line in Coconut source)
# (Python picks the class of an OSError, and so its IOErrorType, from its errno)
    err = OSError(_from_maybe(code), _description(e), _from_maybe(ioeGetFileName(e)))  #66 (line in Coconut source)
    vars(err).update(ioe_location=ioeGetLocation(e), ioe_handle=_from_maybe(ioeGetHandle(e)))  # NOQA (initializing a new exception)  #67 (line in Coconut source)
    return err  #68 (line in Coconut source)


#: errno :: Lens' IOException (Maybe CInt)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_errno)  #64 (line in Coconut source)


errno: Lens = lens(_get_errno, _with_errno)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)

#: _AlreadyExists :: Prism' IOErrorType ()
_AlreadyExists: Prism = only(AlreadyExists())  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

#: _NoSuchThing :: Prism' IOErrorType ()
_NoSuchThing: Prism = only(NoSuchThing())  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: _ResourceBusy :: Prism' IOErrorType ()
_ResourceBusy: Prism = only(ResourceBusy())  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)

#: _ResourceExhausted :: Prism' IOErrorType ()
_ResourceExhausted: Prism = only(ResourceExhausted())  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

#: _EOF :: Prism' IOErrorType ()
_EOF: Prism = only(EOF())  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)

#: _IllegalOperation :: Prism' IOErrorType ()
_IllegalOperation: Prism = only(IllegalOperation())  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)

#: _PermissionDenied :: Prism' IOErrorType ()
_PermissionDenied: Prism = only(PermissionDenied())  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: _UserError :: Prism' IOErrorType ()
_UserError: Prism = only(UserError())  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: _UnsatisfiedConstraints :: Prism' IOErrorType ()
_UnsatisfiedConstraints: Prism = only(UnsatisfiedConstraints())  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

#: _SystemError :: Prism' IOErrorType ()
_SystemError: Prism = only(SystemFailure())  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

#: _ProtocolError :: Prism' IOErrorType ()
_ProtocolError: Prism = only(ProtocolError())  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)

#: _OtherError :: Prism' IOErrorType ()
_OtherError: Prism = only(OtherError())  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

#: _InvalidArgument :: Prism' IOErrorType ()
_InvalidArgument: Prism = only(InvalidArgument())  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)

#: _InappropriateType :: Prism' IOErrorType ()
_InappropriateType: Prism = only(InappropriateType())  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)

#: _HardwareFault :: Prism' IOErrorType ()
_HardwareFault: Prism = only(HardwareFault())  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: _UnsupportedOperation :: Prism' IOErrorType ()
_UnsupportedOperation: Prism = only(UnsupportedOperation())  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: _TimeExpired :: Prism' IOErrorType ()
_TimeExpired: Prism = only(TimeExpired())  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)

#: _ResourceVanished :: Prism' IOErrorType ()
_ResourceVanished: Prism = only(ResourceVanished())  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)

#: _Interrupted :: Prism' IOErrorType ()
_Interrupted: Prism = only(Interrupted())  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "errorType",  #133 (line in Coconut source)
    "location",  #134 (line in Coconut source)
    "description",  #135 (line in Coconut source)
    "handle",  #136 (line in Coconut source)
    "fileName",  #137 (line in Coconut source)
    "errno",  #138 (line in Coconut source)
    "_AlreadyExists",  #139 (line in Coconut source)
    "_NoSuchThing",  #140 (line in Coconut source)
    "_ResourceBusy",  #141 (line in Coconut source)
    "_ResourceExhausted",  #142 (line in Coconut source)
    "_EOF",  #143 (line in Coconut source)
    "_IllegalOperation",  #144 (line in Coconut source)
    "_PermissionDenied",  #145 (line in Coconut source)
    "_UserError",  #146 (line in Coconut source)
    "_UnsatisfiedConstraints",  #147 (line in Coconut source)
    "_SystemError",  #148 (line in Coconut source)
    "_ProtocolError",  #149 (line in Coconut source)
    "_OtherError",  #150 (line in Coconut source)
    "_InvalidArgument",  #151 (line in Coconut source)
    "_InappropriateType",  #152 (line in Coconut source)
    "_HardwareFault",  #153 (line in Coconut source)
    "_UnsupportedOperation",  #154 (line in Coconut source)
    "_TimeExpired",  #155 (line in Coconut source)
    "_ResourceVanished",  #156 (line in Coconut source)
    "_Interrupted"]  #157 (line in Coconut source)
